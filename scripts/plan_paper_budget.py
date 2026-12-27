#!/usr/bin/env python3
"""Build an adaptive CUMCM or MCM/ICM paper page budget from question-level evidence load.

- CUMCM: keeps the one-page abstract, the official body (26-28 page hard band),
  and the completeness-driven appendix in three separate accounting buckets.
- MCM/ICM: plans the complete main solution within COMAP's 25-page ceiling
  (Summary Sheet + body + references + compact appendix + optional Letter/Memo
  all inside 25 pages; recommended band 22-25, hard band 20-25), while keeping
  the Report on Use of AI in a separate bucket outside the 25-page limit.

Output is written to ``analysis/page_budget.json`` and re-measured after render.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import sys
import tempfile
from pathlib import Path
from typing import Any, Sequence

try:
    from scripts.console import configure_stdio
except ImportError:
    from console import configure_stdio


COMPETITIONS = ("cumcm", "mcm")

# CUMCM parameters (unchanged for backward compatibility)
PROFILE_TARGETS = {"compact": 26, "balanced": 27, "dense": 28}  # 2026-08-20 起正文 26-28 页为硬性区间（用户决策），替换原 30 页上限口径
OFFICIAL_BODY_HARD_CAP = 28  # 硬性上限
OFFICIAL_BODY_HARD_FLOOR = 26  # 硬性下限
ABSTRACT_PAGES = 1

# MCM/ICM parameters (COMAP 2027 baseline: complete main solution <= 25 pages)
MCM_PROFILE_TARGETS = {"compact": 22, "balanced": 24, "dense": 25}
MCM_MAIN_SOLUTION_HARD_CAP = 25
MCM_MAIN_SOLUTION_HARD_FLOOR = 20
MCM_SUMMARY_PAGES = 1

SCORE_FIELDS = (
    "importance",
    "scenario_load",
    "derivation_depth",
    "novelty_evidence",
    "validation_load",
    "downstream_reuse",
)
FIELD_WEIGHTS = {
    "importance": 0.30,
    "scenario_load": 0.12,
    "derivation_depth": 0.20,
    "novelty_evidence": 0.18,
    "validation_load": 0.14,
    "downstream_reuse": 0.06,
}
DEFAULT_APPENDIX_ITEMS = (
    "完整可运行的源代码与必要注释",
    "输入输出及支撑材料文件清单",
    "复现实验的环境、依赖、随机种子与运行命令",
    "正文无法容纳但结论依赖的补充表格、诊断图或推导",
)
MCM_DEFAULT_APPENDIX_ITEMS = (
    "Data provenance, preprocessing summary, and license/access notes",
    "Consolidated parameter table (values, units, sources, and roles)",
    "Compact algorithm pseudocode or entry command, software environment, and random seeds",
    "Essential diagnostic tables or derivations omitted from the main narrative",
)


class BudgetError(ValueError):
    """Raised when a requested budget cannot satisfy the planner contract."""


def _require_number(value: Any, field: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise BudgetError(f"{field} must be a number")
    number = float(value)
    if not math.isfinite(number):
        raise BudgetError(f"{field} must be finite")
    return number


def _score(value: Any, field: str) -> float:
    number = _require_number(value, field)
    if not 0 <= number <= 5:
        raise BudgetError(f"{field} must be between 0 and 5")
    return number


def _discount(value: Any, field: str) -> float:
    number = _require_number(value, field)
    if not 0 <= number <= 1:
        raise BudgetError(f"{field} must be between 0 and 1")
    return number


def _resolve_competition(payload: dict[str, Any], competition_override: str | None) -> str:
    competition = (competition_override or str(payload.get("competition", "cumcm"))).strip().lower()
    if competition not in COMPETITIONS:
        raise BudgetError(f"competition must be one of: {', '.join(COMPETITIONS)}")
    return competition


def _resolve_target(
    payload: dict[str, Any],
    profile_override: str | None,
    target_override: int | None,
    *,
    competition: str = "cumcm",
) -> tuple[str, int]:
    targets = MCM_PROFILE_TARGETS if competition == "mcm" else PROFILE_TARGETS
    hard_cap = MCM_MAIN_SOLUTION_HARD_CAP if competition == "mcm" else OFFICIAL_BODY_HARD_CAP
    hard_floor = MCM_MAIN_SOLUTION_HARD_FLOOR if competition == "mcm" else OFFICIAL_BODY_HARD_FLOOR

    profile = profile_override or str(payload.get("profile", "balanced"))
    if profile not in targets:
        raise BudgetError(f"profile must be one of: {', '.join(targets)}")

    explicit = target_override
    if explicit is None:
        explicit = (
            payload.get("main_solution_target")
            if competition == "mcm" and "main_solution_target" in payload
            else payload.get("official_body_target")
        )
    if explicit is None:
        target = targets[profile]
    else:
        if isinstance(explicit, bool) or not isinstance(explicit, int):
            field_name = "main_solution_target" if competition == "mcm" else "official_body_target"
            raise BudgetError(f"{field_name} must be an integer")
        target = explicit
    if target > hard_cap:
        label = "MCM 25-page main solution" if competition == "mcm" else "CUMCM"
        raise BudgetError(
            f"target={target} exceeds the {label} hard cap of {hard_cap} (hard band {hard_floor}-{hard_cap})"
        )
    if target < hard_floor:
        label = "MCM" if competition == "mcm" else "CUMCM"
        raise BudgetError(
            f"target={target} is below the {label} hard floor of {hard_floor} (hard band {hard_floor}-{hard_cap})"
        )
    return profile, target


def _section_envelope(target: int) -> dict[str, int]:
    """Reserve CUMCM body pages, leaving the exact remainder for the question core."""
    front = max(2, round(target * 0.10))
    validation = max(2, round(target * 0.08))
    evaluation_ai_refs = max(2, round(target * 0.08))
    core = target - front - validation - evaluation_ai_refs
    if core < 1:
        raise BudgetError("official body target leaves no pages for the core model")
    return {
        "front": front,
        "core": core,
        "validation": validation,
        "evaluation_ai_refs": evaluation_ai_refs,
    }


def _mcm_section_envelope(
    target: int,
    *,
    has_stakeholder_deliverable: bool = False,
    appendix_pages: int = 1,
) -> dict[str, int]:
    """Reserve MCM/ICM pages inside the unified <=25-page main solution."""
    if isinstance(appendix_pages, bool) or not isinstance(appendix_pages, int) or not 0 <= appendix_pages <= 4:
        raise BudgetError("MCM appendix.target_pages must be an integer between 0 and 4")
    body_budget = target - MCM_SUMMARY_PAGES - appendix_pages
    front = max(2, round(body_budget * 0.14))
    validation = max(2, round(body_budget * 0.10))
    evaluation_refs = max(2, round(body_budget * 0.12))
    deliverable = 1 if has_stakeholder_deliverable else 0
    core = body_budget - front - validation - evaluation_refs - deliverable
    if core < 1:
        raise BudgetError("MCM main_solution_target leaves no pages for the core model")
    return {
        "summary_sheet": MCM_SUMMARY_PAGES,
        "front": front,
        "core": core,
        "validation": validation,
        "evaluation_refs": evaluation_refs,
        "stakeholder_deliverable": deliverable,
        "appendix": appendix_pages,
    }


def _normalize_questions(raw_questions: Any) -> list[dict[str, Any]]:
    if not isinstance(raw_questions, list) or not raw_questions:
        raise BudgetError("questions must be a non-empty list")
    normalized: list[dict[str, Any]] = []
    identifiers: set[str] = set()
    for index, raw in enumerate(raw_questions, start=1):
        if not isinstance(raw, dict):
            raise BudgetError(f"questions[{index - 1}] must be an object")
        identifier = str(raw.get("id", f"Q{index}")).strip()
        if not identifier:
            raise BudgetError(f"questions[{index - 1}].id must not be empty")
        if identifier in identifiers:
            raise BudgetError(f"duplicate question id: {identifier}")
        identifiers.add(identifier)

        scores = {field: _score(raw.get(field, 3), f"{identifier}.{field}") for field in SCORE_FIELDS}
        reuse_discount = _discount(raw.get("reuse_discount", 0), f"{identifier}.reuse_discount")
        raw_weight = sum(scores[field] * FIELD_WEIGHTS[field] for field in SCORE_FIELDS)
        effective_weight = max(0.05, raw_weight * (1 - 0.5 * reuse_discount))
        normalized.append(
            {
                "id": identifier,
                "title": str(raw.get("title", identifier)).strip() or identifier,
                "scores": scores,
                "reuse_discount": reuse_discount,
                "raw_weight": raw_weight,
                "effective_weight": effective_weight,
            }
        )
    return normalized


def _largest_remainder(total_pages: int, questions: Sequence[dict[str, Any]]) -> list[int]:
    if total_pages < len(questions):
        raise BudgetError(
            f"core allocation has {total_pages} pages for {len(questions)} questions; "
            "increase target or combine non-independent questions"
        )
    remaining = total_pages - len(questions)
    total_weight = sum(float(question["effective_weight"]) for question in questions)
    quotas = [remaining * float(question["effective_weight"]) / total_weight for question in questions]
    pages = [1 + math.floor(quota) for quota in quotas]
    unassigned = total_pages - sum(pages)
    order = sorted(
        range(len(questions)),
        key=lambda index: (quotas[index] - math.floor(quotas[index]), questions[index]["effective_weight"], -index),
        reverse=True,
    )
    for index in order[:unassigned]:
        pages[index] += 1
    return pages


def _appendix_plan(payload: dict[str, Any]) -> dict[str, Any]:
    appendix = payload.get("appendix", {})
    if appendix is None:
        appendix = {}
    if not isinstance(appendix, dict):
        raise BudgetError("appendix must be an object")
    estimate = appendix.get("estimated_pages")
    if estimate is not None:
        if isinstance(estimate, bool) or not isinstance(estimate, int) or estimate < 0:
            raise BudgetError("appendix.estimated_pages must be a non-negative integer or null")
    raw_items = appendix.get("required_items", list(DEFAULT_APPENDIX_ITEMS))
    if not isinstance(raw_items, list) or not all(isinstance(item, str) and item.strip() for item in raw_items):
        raise BudgetError("appendix.required_items must be a list of non-empty strings")
    return {
        "counted_separately": True,
        "allocation_policy": "completeness_driven",
        "page_cap": None,
        "estimated_pages": estimate,
        "required_items": [item.strip() for item in raw_items],
        "instruction": "附录按复现完整性决定长度，不为追求页数而堆放正文性论证；以当年官方规则为最终依据。",
    }


def _build_question_plans(
    questions: Sequence[dict[str, Any]],
    allocated_pages: Sequence[int],
    target: int,
    core_pages: int,
    *,
    chinese: bool = True,
) -> list[dict[str, Any]]:
    plans: list[dict[str, Any]] = []
    for question, pages in zip(questions, allocated_pages):
        body_share = pages / target
        core_share = pages / core_pages
        under = core_share < 0.12
        over = core_share > 0.45
        if chinese:
            reason = (
                "核心问题篇幅占比低于 12%，须说明该问为何可短篇幅闭环"
                if under
                else "核心问题篇幅占比高于 45%，须说明该问为何应成为主导证据链"
                if over
                else None
            )
        else:
            reason = (
                "Core share is below 12%; explain why this subproblem closes cleanly in compact space."
                if under
                else "Core share exceeds 45%; justify why this subproblem anchors the primary evidence chain."
                if over
                else None
            )
        plans.append(
            {
                "id": question["id"],
                "title": question["title"],
                "pages": pages,
                "official_body_share": round(body_share, 4),
                "core_share": round(core_share, 4),
                "weight_inputs": {
                    **question["scores"],
                    "reuse_discount": question["reuse_discount"],
                },
                "effective_weight": round(float(question["effective_weight"]), 6),
                "justification_flags": {
                    "under_12_percent": under,
                    "over_45_percent": over,
                    "requires_justification": under or over,
                    "reason": reason,
                },
            }
        )
    return plans


def _build_mcm_budget(
    payload: dict[str, Any],
    *,
    profile_override: str | None = None,
    target_override: int | None = None,
) -> dict[str, Any]:
    profile, target = _resolve_target(payload, profile_override, target_override, competition="mcm")
    has_deliverable = bool(payload.get("has_stakeholder_deliverable", False))
    appendix_cfg = payload.get("appendix") or {}
    if not isinstance(appendix_cfg, dict):
        raise BudgetError("appendix must be an object")
    appendix_pages = appendix_cfg.get("target_pages", 1)
    envelope = _mcm_section_envelope(
        target,
        has_stakeholder_deliverable=has_deliverable,
        appendix_pages=appendix_pages,
    )
    questions = _normalize_questions(payload.get("questions"))
    allocated_pages = _largest_remainder(envelope["core"], questions)
    question_plans = _build_question_plans(
        questions, allocated_pages, target, envelope["core"], chinese=False
    )

    raw_items = appendix_cfg.get("required_items", list(MCM_DEFAULT_APPENDIX_ITEMS))
    if not isinstance(raw_items, list) or not all(isinstance(item, str) and item.strip() for item in raw_items):
        raise BudgetError("appendix.required_items must be a list of non-empty strings")

    section_total = sum(envelope.values())
    main_solution = {
        "profile": profile,
        "target_pages": target,
        "hard_cap_pages": MCM_MAIN_SOLUTION_HARD_CAP,
        "hard_floor_pages": MCM_MAIN_SOLUTION_HARD_FLOOR,
        "within_hard_band": MCM_MAIN_SOLUTION_HARD_FLOOR <= target <= MCM_MAIN_SOLUTION_HARD_CAP,
        "has_stakeholder_deliverable": has_deliverable,
        "sections": {
            "summary_sheet": {
                "pages": envelope["summary_sheet"],
                "scope": "Page 1 COMAP Summary Sheet (counted inside the 25-page main solution)",
            },
            "front": {
                "pages": envelope["front"],
                "scope": "Problem Context, Analysis/Framework, Supported Assumptions, and Notation",
            },
            "core": {
                "pages": envelope["core"],
                "scope": "Subproblem formulations, algorithms, results, and visual evidence",
            },
            "validation": {
                "pages": envelope["validation"],
                "scope": "Validation, multivariate sensitivity, robustness bounds, and failure conditions",
            },
            "evaluation_refs": {
                "pages": envelope["evaluation_refs"],
                "scope": "Strengths, limitations, transfer conditions, conclusions, and verified references",
            },
            "stakeholder_deliverable": {
                "pages": envelope["stakeholder_deliverable"],
                "scope": "Problem-specific Letter/Memo/Policy Brief (0 pages unless explicitly requested)",
            },
            "appendix": {
                "pages": envelope["appendix"],
                "scope": "Compact reproducibility material inside the 25-page limit (no raw code dump)",
            },
        },
        "questions": question_plans,
        "accounting": {
            "section_pages_sum": section_total,
            "question_pages_sum": sum(allocated_pages),
            "core_pages": envelope["core"],
            "sum_matches_target": section_total == target and sum(allocated_pages) == envelope["core"],
        },
    }

    return {
        "schema_version": "1.0",
        "artifact": "analysis/page_budget.json",
        "competition": "mcm",
        "summary_sheet": {
            "pages": MCM_SUMMARY_PAGES,
            "counted_separately": False,
            "instruction": "Page 1 is the COMAP Summary Sheet and counts toward the 25-page main solution limit.",
        },
        "main_solution": main_solution,
        "appendix": {
            "counted_separately": False,
            "allocation_policy": "compact_reproducibility",
            "target_pages": appendix_pages,
            "page_cap": 4,
            "required_items": [item.strip() for item in raw_items],
            "instruction": "Keep appendix material compact inside the 25-page COMAP limit; archive complete runnable code in the reproducibility folder.",
        },
        "ai_report": {
            "counted_separately": True,
            "allocation_policy": "comap_excluded_from_25_page_limit",
            "page_cap": None,
            "instruction": "Append 'Report on Use of AI' after the main solution; COMAP excludes it from the 25-page limit.",
        },
        "review_gate": {
            "remeasure_after_render": True,
            "required_checks": [
                "Verify page 1 is strictly the Summary Sheet and body starts on page 2",
                "Verify main_solution_pages (Summary + body + references + appendix + Letter/Memo) <= 25",
                "Verify Report on Use of AI follows the main solution and is excluded from the 25-page count",
                "Justify any core subproblem below 12% or above 45% of core pages",
            ],
        },
        "disclaimer": (
            "This page budget combines COMAP's 25-page main-solution ceiling with empirical observations "
            "from Outstanding Winner papers; current-year COMAP instructions and prompt requirements always prevail."
        ),
    }


def build_budget(
    payload: dict[str, Any],
    *,
    competition_override: str | None = None,
    profile_override: str | None = None,
    target_override: int | None = None,
) -> dict[str, Any]:
    """Return the deterministic ``analysis/page_budget.json`` payload."""
    if not isinstance(payload, dict):
        raise BudgetError("input JSON root must be an object")
    competition = _resolve_competition(payload, competition_override)
    if competition == "mcm":
        return _build_mcm_budget(
            payload,
            profile_override=profile_override,
            target_override=target_override,
        )

    profile, target = _resolve_target(payload, profile_override, target_override, competition="cumcm")
    envelope = _section_envelope(target)
    questions = _normalize_questions(payload.get("questions"))
    allocated_pages = _largest_remainder(envelope["core"], questions)
    question_plans = _build_question_plans(
        questions, allocated_pages, target, envelope["core"], chinese=True
    )

    section_total = sum(envelope.values())
    return {
        "schema_version": "1.0",
        "artifact": "analysis/page_budget.json",
        "competition": "cumcm",
        "abstract": {
            "pages": ABSTRACT_PAGES,
            "counted_separately": True,
            "instruction": "电子版第一页放摘要；本工具将其与官方正文预算分账。",
        },
        "official_body": {
            "profile": profile,
            "target_pages": target,
            "hard_cap_pages": OFFICIAL_BODY_HARD_CAP,
            "hard_floor_pages": OFFICIAL_BODY_HARD_FLOOR,
            "within_hard_band": OFFICIAL_BODY_HARD_FLOOR <= target <= OFFICIAL_BODY_HARD_CAP,
            "sections": {
                "front": {
                    "pages": envelope["front"],
                    "scope": "问题重述、问题分析、假设与符号；只保留后文会调用的内容",
                },
                "core": {
                    "pages": envelope["core"],
                    "scope": "各问的模型、算法、结果与就地解释",
                },
                "validation": {
                    "pages": envelope["validation"],
                    "scope": "稳健性、灵敏度、误差、基线/消融与适用边界",
                },
                "evaluation_ai_refs": {
                    "pages": envelope["evaluation_ai_refs"],
                    "scope": "模型评价、关键 AI 使用声明、参考文献",
                },
            },
            "questions": question_plans,
            "accounting": {
                "section_pages_sum": section_total,
                "question_pages_sum": sum(allocated_pages),
                "core_pages": envelope["core"],
                "sum_matches_target": section_total == target and sum(allocated_pages) == envelope["core"],
            },
        },
        "appendix": _appendix_plan(payload),
        "review_gate": {
            "remeasure_after_render": True,
            "required_checks": [
                "按当年官方模板重新确认摘要、正文与附录的页界",
                "核对实际正文页数落在 26-28 页硬性区间内",
                "逐一解释占正文不足 12% 或超过 45% 的问题篇幅",
                "确认附录中的代码、文件清单和复现说明完整且没有正文性填充",
            ],
        },
        "disclaimer": (
            "本预算来自写作启发式与小样本获奖论文观察，不是官方页数规则，也不保证获奖；"
            "如当年通知、模板或赛题结构与本预算冲突，必须以当年官方文件和实际证据链为准。"
        ),
    }


def atomic_json_write(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temp_name = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            json.dump(payload, handle, ensure_ascii=False, indent=2)
            handle.write("\n")
        os.replace(temp_name, path)
    except Exception:
        try:
            os.unlink(temp_name)
        except FileNotFoundError:
            pass
        raise


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Create an adaptive CUMCM or MCM/ICM page budget (default output: analysis/page_budget.json)."
    )
    parser.add_argument("--input", required=True, help="JSON file containing questions and optional profile/appendix")
    parser.add_argument("--output", default="analysis/page_budget.json", help="Output JSON path")
    parser.add_argument("--competition", choices=COMPETITIONS, help="Override competition (cumcm | mcm)")
    parser.add_argument("--profile", choices=tuple(PROFILE_TARGETS), help="Override the input profile")
    parser.add_argument("--target", type=int, help="Override target pages (CUMCM 26-28; MCM 20-25)")
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    args = parse_args(argv)
    try:
        input_path = Path(args.input).expanduser().resolve()
        with input_path.open("r", encoding="utf-8") as handle:
            payload = json.load(handle)
        budget = build_budget(
            payload,
            competition_override=args.competition,
            profile_override=args.profile,
            target_override=args.target,
        )
        output_path = Path(args.output).expanduser().resolve()
        atomic_json_write(output_path, budget)
    except (OSError, json.JSONDecodeError, BudgetError) as exc:
        print(f"page-budget error: {exc}", file=sys.stderr)
        return 2
    if budget["competition"] == "mcm":
        print(
            json.dumps(
                {
                    "output": str(output_path),
                    "competition": "mcm",
                    "main_solution_pages": budget["main_solution"]["target_pages"],
                },
                ensure_ascii=False,
            )
        )
    else:
        print(
            json.dumps(
                {
                    "output": str(output_path),
                    "competition": "cumcm",
                    "official_body_pages": budget["official_body"]["target_pages"],
                },
                ensure_ascii=False,
            )
        )
    return 0


if __name__ == "__main__":
    configure_stdio()
    raise SystemExit(main())
