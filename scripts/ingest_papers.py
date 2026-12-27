"""
This maintenance-only script processes PDFs supplied by a maintainer who has
permission to use them. Keep the input directory outside the repository and
never commit PDFs, extracted text, or sentence-level output.

ingest_papers.py — 离线烘焙: 从仓库外、经许可使用的来源文档
                    抽取定量统计, 生成聚合观察文件 (CUMCM / MCM).

这是 skill 维护期的一次性脚本, 不在运行时调用。
烘焙后的聚合统计在 L1 critic 评分时只作为异常提示，不是官方阈值。

依赖: pdfplumber 或 pymupdf (pip install pdfplumber)

用法:
    python scripts/ingest_papers.py --competition cumcm --papers-dir <private-paper-dir> \
                                     --output competitions/cumcm/empirical_notes.md
    python scripts/ingest_papers.py --competition mcm --papers-dir <private-paper-dir> \
                                     --output competitions/mcm/empirical_notes.md \
                                     --json-output competitions/mcm/empirical.json \
                                     --manifest-output competitions/mcm/empirical_manifest.json
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path

try:
    from scripts.console import configure_stdio
except ImportError:
    from console import configure_stdio


def extract_pdf_pages(pdf_path: Path) -> list[str]:
    """Extract per-page text using pymupdf (fast) with pdfplumber fallback."""
    try:
        import pymupdf  # type: ignore

        doc = pymupdf.open(str(pdf_path))
        pages = [(page.get_text("text") or "") for page in doc]
        doc.close()
        return pages
    except ImportError:
        pass
    try:
        import pdfplumber  # type: ignore
    except ImportError as exc:
        raise ImportError(
            "需 pip install pdfplumber 或 pymupdf (见 templates/shared/requirements.txt)"
        ) from exc
    pages: list[str] = []
    try:
        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                pages.append(page.extract_text() or "")
    except Exception as e:
        print(f"⚠ 无法读取 {pdf_path.name}: {e}")
    return pages


def extract_pdf_text(pdf_path: Path) -> str:
    return "\n".join(extract_pdf_pages(pdf_path))


def parse_filename_year(name: str) -> int | None:
    m = re.search(r"(20\d{2})", name)
    return int(m.group(1)) if m else None


def parse_filename_letter(name: str) -> str | None:
    m = re.search(r"20\d{2}[-_/ ]([A-F])\b", name, re.IGNORECASE)
    if m:
        return m.group(1).upper()
    m = re.match(r"^([A-F])[-_]", name, re.IGNORECASE)
    return m.group(1).upper() if m else None


def analyze_paper(text: str, filename: str) -> dict:
    """CUMCM-oriented Chinese paper metrics."""
    if not text:
        return {}
    chinese_chars = sum(1 for c in text if "\u4e00" <= c <= "\u9fff")
    english_words = len(re.findall(r"\b[A-Za-z]+\b", text))
    total_chars = chinese_chars + english_words

    section_pattern = re.compile(r"^\s*(\d+)[\.、]\s+\S", re.MULTILINE)
    sections = sorted(set(int(m.group(1)) for m in section_pattern.finditer(text)))
    n_sections = len(sections)

    subsection_pattern = re.compile(r"^\s*(\d+\.\d+)\s+\S", re.MULTILINE)
    subsections = sorted(set(m.group(1) for m in subsection_pattern.finditer(text)))
    n_subsections = len(subsections)

    n_figures = len(set(re.findall(r"图\s*(\d+)", text)))
    n_tables = len(set(re.findall(r"表\s*(\d+)", text)))
    formulas = re.findall(r"\(\d+\.\d+\)|\(\d+\)", text)
    n_formulas = len(set(formulas))

    abstract = ""
    abstract_patterns = [
        r"摘\s*要\s*[::\s\n]+(.{100,1800}?)(?=关\s*键\s*词|关\s*键\s*字|\n\s*\d+[、.]\s+\S)",
        r"Abstract\s*[::\s\n]+(.{100,1800}?)(?=Keywords|Key\s*words|关键词)",
        r"摘\s*要(.{100,1800}?)(?=关键词|一[、.]|\n1[、.]\s)",
    ]
    for pat in abstract_patterns:
        m = re.search(pat, text, re.DOTALL | re.IGNORECASE)
        if m:
            abstract = m.group(1).strip()[:1500]
            break
    if not abstract or len(abstract) < 100:
        abstract = text[:1500]

    keywords_match = re.search(r"关键词?\s*[::]?\s*([^\n]{5,150})", text)
    keywords = keywords_match.group(1).strip() if keywords_match else ""
    n_keywords = len([k for k in re.split(r"[,、;\s]+", keywords) if k.strip()])

    n_refs = len(re.findall(r"\[\s*\d+\s*\]", text))

    has_quant_results = bool(
        re.search(
            r"\d+\.?\d*\s*(?:%|元|件|km|kg|m/s|分钟|小时|倍|x|百分点|个|次|台)",
            abstract,
        )
    )
    abstract_word_count = sum(1 for c in abstract if "\u4e00" <= c <= "\u9fff")
    five_para_signals = sum(
        [
            bool(re.search(r"针对.{0,30}问题", abstract)),
            bool(re.search(r"问题一|问题二|问题三", abstract)),
            bool(re.search(r"灵敏度|稳健性|鲁棒", abstract)),
            bool(re.search(r"创新|首次|可推广", abstract)),
            bool(re.search(r"得到|求解|结果", abstract)),
        ]
    )

    return {
        "filename": filename,
        "year": parse_filename_year(filename),
        "letter": parse_filename_letter(filename),
        "total_chars": total_chars,
        "chinese_chars": chinese_chars,
        "english_words": english_words,
        "n_sections": n_sections,
        "sections_present": sections,
        "n_subsections": n_subsections,
        "n_figures": n_figures,
        "n_tables": n_tables,
        "n_formulas": n_formulas,
        "abstract_chinese_chars": abstract_word_count,
        "abstract_quant_results": has_quant_results,
        "abstract_5para_signals": five_para_signals,
        "n_keywords": n_keywords,
        "n_refs": n_refs,
    }


def analyze_mcm_paper(pages_text: list[str], filename: str) -> dict:
    """MCM/ICM English paper metrics aligned with COMAP structure."""
    full_text = "\n".join(pages_text)
    en_words = len(re.findall(r"\b[A-Za-z]{2,}\b", full_text))
    n_pages = len(pages_text)
    if en_words < 400:
        return {}

    ai_start = None
    for idx, pt in enumerate(pages_text, 1):
        if idx >= 10 and re.search(
            r"(?:Report\s+on\s+Use\s+of\s+AI|AI\s+Use\s+Report|Use\s+of\s+AI\s+Tools)",
            pt,
            re.IGNORECASE,
        ):
            ai_start = idx
            break
    main_pages = (ai_start - 1) if ai_start else n_pages

    p1 = pages_text[0] if pages_text else ""
    summary_text = p1
    if len(re.findall(r"\b[A-Za-z]{2,}\b", p1)) < 80 and len(pages_text) > 1:
        summary_text = pages_text[1]
    summary_words = len(re.findall(r"\b[A-Za-z]{2,}\b", summary_text))
    has_quant = bool(
        re.search(
            r"\b\d+(?:\.\d+)?\s*(?:%|percent|km|m|kg|GW|MW|USD|\$|years?|days?|hours?|million|billion|times|x|R\^?2|RMSE|MAE|AUC)\b",
            summary_text,
            re.IGNORECASE,
        )
    )
    summary_anchors = sum(
        [
            bool(re.search(r"\b(?:address|investigate|problem|challenge|context|task)\b", summary_text, re.IGNORECASE)),
            bool(re.search(r"\b(?:model|develop|formulate|framework|algorithm|method|approach)\b", summary_text, re.IGNORECASE)),
            has_quant,
            bool(re.search(r"\b(?:sensitivity|robust|validat|error|accurac|perturbation|stability)\b", summary_text, re.IGNORECASE)),
            bool(re.search(r"\b(?:recommend|policy|conclu|memo|letter|implication|suggest|limitation)\b", summary_text, re.IGNORECASE)),
        ]
    )

    kw_match = re.search(r"Key\s*words?\s*[:\-]\s*([^\n]{5,260})", summary_text, re.IGNORECASE)
    n_keywords = 0
    if kw_match:
        kws = [k.strip() for k in re.split(r"[,;·•|]+", kw_match.group(1)) if len(k.strip()) >= 2]
        n_keywords = min(len(kws), 12)

    body_text = "\n".join(pages_text[:main_pages])
    main_secs = set(
        int(m.group(1))
        for m in re.finditer(r"^\s*(\d{1,2})[\.\s]\s*[A-Z][A-Za-z\s,\-&]{2,60}$", body_text, re.MULTILINE)
        if 1 <= int(m.group(1)) <= 15
    )
    sub_secs = set(m.group(1) for m in re.finditer(r"^\s*(\d{1,2}\.\d{1,2})\s+[A-Z]", body_text, re.MULTILINE))
    figs = set(m.group(1) for m in re.finditer(r"\b(?:Figure|Fig\.)\s*(\d{1,2})\b", body_text))
    tabs = set(m.group(1) for m in re.finditer(r"\bTable\s*(\d{1,2})\b", body_text))
    eqs = set(m.group(1) for m in re.finditer(r"(?m)(?:^|\s)\((\d{1,2}(?:\.\d{1,2})?)\)\s*$", body_text))
    eq_refs = set(m.group(1) for m in re.finditer(r"\b(?:Eq\.?|Equation)\s*\(?(\d{1,2}(?:\.\d{1,2})?)\)?", body_text, re.IGNORECASE))
    n_formulas = max(len(eqs), len(eq_refs))

    ref_pos = max(body_text.rfind("References"), body_text.rfind("REFERENCES"))
    ref_entries = 0
    if ref_pos > 0:
        ref_chunk = body_text[ref_pos : ref_pos + 15000]
        bracket_ids = set(int(m.group(1)) for m in re.finditer(r"(?m)^\s*\[(\d{1,3})\]", ref_chunk))
        dot_ids = set(int(m.group(1)) for m in re.finditer(r"(?m)^\s*(\d{1,3})\.\s+[A-Z]", ref_chunk))
        ref_entries = max(len(bracket_ids), len(dot_ids))
    if ref_entries == 0:
        ref_entries = len(set(int(m.group(1)) for m in re.finditer(r"\[(\d{1,2})\]", body_text)))

    return {
        "filename": filename,
        "year": parse_filename_year(filename),
        "letter": parse_filename_letter(filename),
        "doc_words_en": en_words,
        "doc_chars_total": len(full_text),
        "page_count": n_pages,
        "main_solution_pages": main_pages,
        "main_section_count": len(main_secs),
        "sub_section_count": len(sub_secs),
        "figure_count": len(figs),
        "table_count": len(tabs),
        "formula_count": n_formulas,
        "summary_words": summary_words,
        "summary_quant_results": has_quant,
        "summary_anchor_hits": summary_anchors,
        "keyword_count": n_keywords,
        "reference_count": ref_entries,
        "has_toc": bool(re.search(r"\b(?:Contents|Table of Contents)\b", "\n".join(pages_text[:3]), re.IGNORECASE)),
        "has_memo": bool(re.search(r"\b(?:Memorandum|Memo\b|Dear\s+[A-Z]|Letter\s+to\b|Policy\s+Brief|Non-technical\s+Article)\b", body_text)),
        "has_strengths_weaknesses": bool(re.search(r"\b(?:Strengths?\s+and\s+Weaknesses?|Weaknesses?\s+and\s+Strengths?|Model\s+Evaluation)\b", body_text, re.IGNORECASE)),
        "has_sensitivity": bool(re.search(r"\b(?:Sensitivity\s+Analysis|Robustness\s+Analysis|Stability\s+Analysis)\b", body_text, re.IGNORECASE)),
        "has_appendix": bool(re.search(r"\bAppendix\b", body_text)),
        "has_ai_report": ai_start is not None,
    }


def percentiles(values: list, qs=(25, 50, 75)) -> dict:
    if not values:
        return {}
    sorted_vals = sorted(values)
    n = len(sorted_vals)
    out = {}
    for q in qs:
        idx = max(0, min(n - 1, int(n * q / 100)))
        out[f"p{q}"] = sorted_vals[idx]
    out["min"] = sorted_vals[0]
    out["max"] = sorted_vals[-1]
    out["mean"] = round(sum(sorted_vals) / n, 1)
    return out


def aggregate(stats_list: list) -> dict:
    keys = [
        "total_chars", "chinese_chars", "n_sections", "n_subsections",
        "n_figures", "n_tables", "n_formulas",
        "abstract_chinese_chars", "abstract_5para_signals", "n_keywords", "n_refs",
    ]
    agg = {k: percentiles([s[k] for s in stats_list if k in s]) for k in keys}
    n = len(stats_list)
    agg["pct_with_quantitative_abstract"] = round(
        sum(1 for s in stats_list if s.get("abstract_quant_results")) / n * 100, 1
    )
    agg["pct_5para_full"] = round(
        sum(1 for s in stats_list if s.get("abstract_5para_signals", 0) >= 4) / n * 100, 1
    )
    agg["pct_5para_partial"] = round(
        sum(1 for s in stats_list if s.get("abstract_5para_signals", 0) >= 3) / n * 100, 1
    )
    return agg


def aggregate_mcm(stats_list: list) -> dict:
    dim_specs = [
        ("doc_words_en", "word"),
        ("doc_chars_total", "char"),
        ("page_count", "page"),
        ("main_solution_pages", "page"),
        ("main_section_count", "count"),
        ("sub_section_count", "count"),
        ("figure_count", "count"),
        ("table_count", "count"),
        ("formula_count", "count"),
        ("summary_words", "word"),
        ("summary_anchor_hits", "count"),
        ("keyword_count", "count"),
        ("reference_count", "count"),
    ]
    dims = {}
    for key, unit in dim_specs:
        d = percentiles([s[key] for s in stats_list if key in s])
        if d:
            d["unit"] = unit
            dims[key] = d
    n = len(stats_list)
    signals = {
        "summary_quantitative_ratio": round(sum(1 for s in stats_list if s.get("summary_quant_results")) / n, 3),
        "summary_4plus_anchor_ratio": round(sum(1 for s in stats_list if s.get("summary_anchor_hits", 0) >= 4) / n, 3),
        "summary_3plus_anchor_ratio": round(sum(1 for s in stats_list if s.get("summary_anchor_hits", 0) >= 3) / n, 3),
        "toc_presence_ratio": round(sum(1 for s in stats_list if s.get("has_toc")) / n, 3),
        "memo_letter_presence_ratio": round(sum(1 for s in stats_list if s.get("has_memo")) / n, 3),
        "sensitivity_section_ratio": round(sum(1 for s in stats_list if s.get("has_sensitivity")) / n, 3),
        "strengths_weaknesses_ratio": round(sum(1 for s in stats_list if s.get("has_strengths_weaknesses")) / n, 3),
        "appendix_presence_ratio": round(sum(1 for s in stats_list if s.get("has_appendix")) / n, 3),
        "ai_report_presence_ratio": round(sum(1 for s in stats_list if s.get("has_ai_report")) / n, 3),
    }
    return {"dims": dims, "quality_signals": signals}


def split_by_year(stats_list: list) -> dict:
    groups = defaultdict(list)
    for s in stats_list:
        if s.get("year"):
            groups[s["year"]].append(s)
    return {y: aggregate(g) for y, g in sorted(groups.items())}


def split_by_letter(stats_list: list) -> dict:
    groups = defaultdict(list)
    for s in stats_list:
        if s.get("letter"):
            groups[s["letter"]].append(s)
    return {L: aggregate(g) for L, g in sorted(groups.items())}


def render_markdown(overall: dict, by_year: dict, by_letter: dict, n_total: int) -> str:
    lines = [
        "# CUMCM 来源文档聚合观察 (empirical_distribution)",
        "",
        f"> 从仓库外、经许可使用的 {n_total} 份来源文档自动烘焙；本仓库只保留聚合字段。",
        f"> 烘焙时间: {datetime.now().isoformat(timespec='seconds')}.",
        "> 由 `scripts/ingest_papers.py` 生成。L1 critic 仅将 p 分位作为异常提示，不将其当作官方规则或获奖阈值。",
        "",
        "---",
        "",
        f"## 1. 整体分布 (全部 {n_total} 篇)",
        "",
        "| 指标 | min | p25 | p50 (median) | p75 | max | mean |",
        "|------|-----|-----|---------|-----|-----|------|",
    ]
    metric_names = {
        "total_chars": "全文字符总数 (中+英)",
        "chinese_chars": "全文中文字符",
        "n_sections": "主章节数",
        "n_subsections": "子章节数",
        "n_figures": "图数",
        "n_tables": "表数",
        "n_formulas": "公式数",
        "abstract_chinese_chars": "摘要中文字数",
        "abstract_5para_signals": "摘要 5 段 anchor 命中数",
        "n_keywords": "关键词数",
        "n_refs": "参考文献数",
    }
    for key, name in metric_names.items():
        if key in overall and overall[key]:
            d = overall[key]
            lines.append(f"| {name} | {d.get('min')} | {d.get('p25')} | {d.get('p50')} | {d.get('p75')} | {d.get('max')} | {d.get('mean')} |")
    lines.extend([
        "",
        "## 2. 摘要质量信号",
        "",
        f"- **含定量结果比例**: {overall['pct_with_quantitative_abstract']}%（用于提醒摘要是否有可追溯结果）",
        f"- **5 段式完整命中 (≥4 anchor)**: {overall['pct_5para_full']}%",
        f"- **5 段式部分命中 (≥3 anchor)**: {overall['pct_5para_partial']}%",
        "",
        "## 3. 按年份分布",
        "",
    ])
    for year, agg in by_year.items():
        lines.extend([
            f"### {year} 年 ({agg.get('pct_with_quantitative_abstract', 0)}% 含定量)",
            "",
            "| 指标 | p25 | p50 | p75 |",
            "|------|-----|-----|-----|",
        ])
        for key in ["chinese_chars", "n_sections", "n_figures", "n_tables", "n_formulas", "abstract_chinese_chars"]:
            if key in agg and agg[key]:
                d = agg[key]
                lines.append(f"| {metric_names[key]} | {d.get('p25')} | {d.get('p50')} | {d.get('p75')} |")
        lines.append("")

    lines.extend(["## 4. 按题号分布", ""])
    for letter, agg in by_letter.items():
        lines.extend([
            f"### {letter} 题",
            "",
            "| 指标 | p25 | p50 | p75 |",
            "|------|-----|-----|-----|",
        ])
        for key in ["chinese_chars", "n_sections", "n_figures", "n_tables", "n_formulas"]:
            if key in agg and agg[key]:
                d = agg[key]
                lines.append(f"| {metric_names[key]} | {d.get('p25')} | {d.get('p50')} | {d.get('p75')} |")
        lines.append("")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--competition",
        choices=("cumcm", "mcm"),
        default="cumcm",
        help="目标竞赛 (cumcm | mcm)",
    )
    parser.add_argument(
        "--papers-dir",
        type=str,
        required=True,
        help="仓库外且已获许可的来源文档目录（不会复制进本仓库）",
    )
    parser.add_argument("--output", type=str, default=None, help="输出 markdown 路径")
    parser.add_argument("--json-output", type=str, default=None, help="可选: 输出 empirical.json 路径")
    parser.add_argument("--manifest-output", type=str, default=None, help="可选: 输出 empirical_manifest.json 路径")
    parser.add_argument("--quiet", action="store_true")
    args = parser.parse_args()

    papers_dir = Path(args.papers_dir)
    if not papers_dir.exists():
        print(f"❌ {papers_dir} 不存在")
        return 1

    pdfs = list(papers_dir.glob("**/*.pdf"))
    if not pdfs:
        print(f"⚠ {papers_dir} 下未找到 PDF")
        return 0

    print(f"扫描 {len(pdfs)} 篇 PDF ({args.competition})...")
    stats_list = []
    for i, pdf in enumerate(pdfs):
        if not args.quiet and (i + 1) % 10 == 0:
            print(f"  已处理 {i+1}/{len(pdfs)}")
        if args.competition == "mcm":
            s = analyze_mcm_paper(extract_pdf_pages(pdf), pdf.name)
        else:
            text = extract_pdf_text(pdf)
            s = analyze_paper(text, pdf.name)
            if s and s.get("total_chars", 0) <= 500:
                s = {}
        if s:
            stats_list.append(s)

    print(f"\n成功提取 {len(stats_list)}/{len(pdfs)} 篇")
    if not stats_list:
        return 1

    if args.competition == "mcm":
        agg = aggregate_mcm(stats_list)
        years = sorted({s["year"] for s in stats_list if s.get("year")})
        by_topic = {}
        for letter in sorted({s["letter"] for s in stats_list if s.get("letter")}):
            sub = [s for s in stats_list if s.get("letter") == letter]
            sub_agg = aggregate_mcm(sub)
            by_topic[letter] = {
                "n": len(sub),
                **{
                    k: {q: sub_agg["dims"][k][q] for q in ("p25", "p50", "p75")}
                    for k in ("doc_words_en", "main_solution_pages", "figure_count", "table_count", "formula_count", "summary_words")
                    if k in sub_agg["dims"]
                },
            }
        empirical_payload = {
            "_doc": f"MCM/ICM 公开样本中 {len(stats_list)} 份可提取文本的观察分位 (p25/p50/p75)；来源清单共 {len(pdfs)} 份。仅用于异常提示，不是 COMAP 官方阈值或获奖预测。",
            "competition": "mcm",
            "source": {
                "papers_total": len(pdfs),
                "papers_extracted": len(stats_list),
                "year_range": f"{years[0]}-{years[-1]}" if years else None,
                "baked_at": datetime.now().strftime("%Y-%m-%d"),
                "baker": "scripts/ingest_papers.py",
                "status": "observational_v1",
            },
            "dims": agg["dims"],
            "quality_signals": {
                **agg["quality_signals"],
                "_note": "仅描述解析器命中率；不构成 COMAP 官方规则或获奖预测。",
            },
            "by_topic": by_topic,
        }
        if args.json_output:
            Path(args.json_output).write_text(
                json.dumps(empirical_payload, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )
            print(f"✅ 已写入 {args.json_output}")
        if args.manifest_output:
            manifest = {
                "schema": "mathmodel-skill/empirical-manifest/v1",
                "competition": "mcm",
                "dataset": "empirical.json",
                "status": "aggregate-only",
                "observed_documents": len(pdfs),
                "extracted_documents": len(stats_list),
                "year_range": [years[0], years[-1]] if years else [],
                "last_verified": datetime.now().strftime("%Y-%m-%d"),
                "generator": "scripts/ingest_papers.py",
                "raw_inputs_public": False,
                "rebuild_note": "Raw papers and extracted text are intentionally excluded. A clean checkout can validate the aggregate schema and provenance, but cannot independently rebuild the measurements without lawfully obtained source files.",
                "public_fields": ["source", "dims", "quality_signals", "by_topic"],
                "excluded_fields": ["pdf", "ocr_text", "source_filenames", "private_team_metadata"],
                "provenance": "PROVENANCE.md",
            }
            Path(args.manifest_output).write_text(
                json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )
            print(f"✅ 已写入 {args.manifest_output}")
        return 0

    overall = aggregate(stats_list)
    by_year = split_by_year(stats_list)
    by_letter = split_by_letter(stats_list)
    if args.output:
        md = render_markdown(overall, by_year, by_letter, len(stats_list))
        Path(args.output).write_text(md, encoding="utf-8")
        print(f"✅ 已写入 {args.output} ({len(md) // 1024} KB)")
    else:
        print(f"摘要中文字数 p25/p50/p75: {overall['abstract_chinese_chars']}")
    return 0


if __name__ == "__main__":
    configure_stdio()
    sys.exit(main())
