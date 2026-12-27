# MCM/ICM 2027 格式、AI 与交付检查

仅在 `decision_log.competition == "mcm"` 时加载。这里是本项目的 MCM/ICM 执行合同；当届 COMAP 官方说明、赛题要求与官方通告始终优先。

## 1. 规则层级与来源

1. 先读取并核验 `competitions/mcm/current_rules.md` 中的 COMAP 官方链接。
2. COMAP 当届官方文件决定参赛资格、总页数、字体下限、页眉控制号、匿名规则、题目特定交付物与 AI 披露要求。
3. 本文件的“维护者策略”是为了形成稳定、高可读性、可复核交付而设置的更严格门槛，不能冒充官方规则；若与当届官方说明或用户明确要求冲突，应记录冲突并服从官方文件或用户要求。

## 2. 官方基线摘要（COMAP 2027）

当前仓库记录的官方基线包括：

- 整篇主解答（main solution）**不超过 25 页**，且该上限**包含** Summary Sheet、正文、参考文献、可选目录、注释、附录、代码以及题目明确要求的 Letter/Memo 等交付物；
- 全文须使用英文，可读正文字号**不小于 12 pt**，以**单个 PDF** 文件提交；
- 第 1 页必须为官方格式的 **Summary Sheet**；每页页眉须包含队号（Team Control Number）与页码（如 `Page X of Y`）；
- 全文、页眉、图表、附录、文件名与 PDF metadata 均不得出现队员姓名、指导教师、学校或机构身份信息；
- 使用 AI 工具时须在正文中规范引用并列入 References，并在 25 页主解答之后附 `Report on Use of AI`（该报告**不计入** 25 页上限）。

上述内容仅为摘要，不替代当届 COMAP 正式文件。来源与复核日期见 `competitions/mcm/current_rules.md`。

## 3. 本项目的维护者策略（有意更严格）

以下门槛是本 skill 为了对标 CUMCM 工程化质量而采用的维护者策略：

- **Summary Sheet（含标题、题号、控制号、摘要正文与关键词）严格恰好 1 页**（编译期 `\PackageError` 拦截）；
- **主解答目标区间控制在 22–25 页**（`compact=22` / `balanced=24` / `dense=25`，硬上限 25 页，允许紧凑题在说明理由后 ≥20 页）；
- 附录服从 **compact reproducibility** 原则：仅放复现结论所需的数据来源、参数清单、核心伪代码/入口说明或关键诊断表，不在 25 页内倾倒冗长代码；完整源码另存 `02_复现与源码留档/`；
- 仅在当前赛题明确要求时加入 Letter / Memo / Policy Brief，禁止按题号 A–F 硬编码；
- 有图意图的流程图使用真实图形（TikZ、PNG、SVG 或 PDF），不使用 `tabular + \rightarrow` 伪造；
- 分组对比箱线图标出适用样本量 `n=`，并在图注中写清坐标轴、单位与核心结论（自解释图注）；
- 参考文献默认要求 `year >= 2000`（经典基础理论/原始数据集/官方政策文件例外，须在 `qa/citation_audit.md` 说明），并逐条核验；
- 任何一项硬门失败都将交付状态标为 `blocked`，但 README 与报告须明确区分“官方硬规则”与“维护者策略”。

## 4. 页数状态口径（四账闭合）

`decision_log.compliance.mcm.paper` 与 `qa/page_structure_audit.json` 同时保存：

- `pdf_total_pages`：最终 PDF 全部物理页；
- `summary_pages`：第 1 页 Summary Sheet 页数（硬门：`== 1`）；
- `main_body_start_pdf_page`、`main_body_end_pdf_page`、`main_body_pages`：主正文起止页及页数（含 Letter/Memo 与 References）；
- `appendix_start_pdf_page`、`appendix_pages`：25 页内紧凑附录起止页与页数（可为 `0`，无独立附录时 `appendix_start_pdf_page` 为 `null`）；
- `main_solution_pages = summary_pages + main_body_pages + appendix_pages`：COMAP 计页主体，硬门须满足 `main_solution_pages <= 25`（维护者推荐 `22 <= main_solution_pages <= 25`，下限放宽至 `20` 仅当 `page_budget.json` 明确记录紧凑说明）；
- `ai_report_start_pdf_page`、`ai_report_pages`：`Report on Use of AI` 起始页及页数（位于主解答之后，不计入 25 页上限）；
- 恒等式：`pdf_total_pages = main_solution_pages + ai_report_pages`。

不得把 `Report on Use of AI` 混入 25 页主解答计数，也不得忽略附录或 Letter/Memo 的页数。

## 5. 电子论文、页眉与匿名检查

- 第 1 页为 Summary Sheet，不含装饰性封面；默认不加目录（除非团队明确分配预算并控制在 25 页内）；
- 页眉包含 `Team #<Control Number>` 与 `Page X of Y`，所有 `MATHMODEL_MCM_*` 占位符必须已替换；
- 正文字号 ≥ 12 pt（LaTeX 文档类为 `12pt`），英文排版自然流畅、无中式直译或未翻译中文残留；
- 论文全文、图表、附录、文件名与 PDF metadata（`pdfauthor`/`pdftitle` 置空）均无学校、队员、导师或城市/国家身份信息；
- 若使用 AI 工具，须在正文相关处标注并在 References 中列出 AI 工具；`Report on Use of AI` 位于 25 页主解答之后。

## 6. AI 使用披露（COMAP 政策对齐）

调用本 skill 辅助建模或写作时，必须按 COMAP 现行 AI 政策如实披露，不得伪装“未使用 AI”。

支持两条一致的台账生成路径：
1. `scripts/render_ai_usage.py --competition mcm`：从 `decision_log.compliance.ai_usage` 渲染 `paper_workspace/11_ai_use_report.md`（保留精确 `query` + `output` 或非对话式 `disclosure` 与 `human_review`）；
2. `scripts/build_ai_disclosure.py --competition mcm --log qa/ai_usage_log.json --output paper_workspace/11_ai_use_report.md`：从关键事件审计台账渲染标准化的 `11_ai_use_report.md`。

三项人工确认字段（`team_led_core_modeling_confirmed`、`human_ai_review_confirmed`、`anonymity_confirmed`）必须由参赛队明确确认后填写，agent 不得自行设为 `true`。

## 7. 运行与打包顺序

```text
修改 .md / .tex / 源数据
→ 运行 plan_paper_budget.py --competition mcm（写作前）
→ 运行 render_ai_usage.py 或 build_ai_disclosure.py 生成 11_ai_use_report.md
→ 运行 render_paper.py --competition mcm 装配并编译 paper.pdf
→ 视觉检查并写入 qa/page_structure_audit.json
→ 运行 validate_delivery.py --workspace <cwd>
→ 运行 package_delivery.py --workspace <cwd>
```

`package_delivery.py` 为 MCM 输出独立版本化文件夹 `delivery/MCM_最终交付包_vNNN/`：
- `01_正式提交/`：单文件正式提交 PDF（`<control_number>.pdf` 或 `MCM_Paper.pdf`）；
- `02_复现与源码留档/`：完整源码、数据、结果、图表、环境依赖与复现说明（供队内复核，不上传 COMAP）；
- `03_QA与审查留档/`：可编辑 `.tex`/`.bib`、统计/引用/一致/视觉/互盲终审与 `mcm_submission_check.json`；
- `04_本地哈希核验/`：本地 MD5 / SHA-256 校验值。

当存在未关闭硬门或人工确认未完成时，仍生成候选交付包并写入 `NOT_SUBMISSION_READY.md`。
