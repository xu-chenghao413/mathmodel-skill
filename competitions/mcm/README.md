# MCM/ICM 美赛特化层

COMAP Mathematical Contest in Modeling (MCM) / Interdisciplinary Contest in Modeling (ICM) 专用资源。当前赛年 COMAP 官方说明与赛题要求优先；规则来源与复核日期见 [`current_rules.md`](./current_rules.md)。

| 字段 | 值 |
|---|---|
| 竞赛代码 | `mcm` |
| 官方名 | COMAP Mathematical / Interdisciplinary Contest in Modeling |
| 时长 | 96 小时 |
| 队员 | 3 人（建模 / 编程 / 写作） |
| 语言 | English |
| LaTeX 编译器 | pdfLaTeX |
| LaTeX 模板 | `templates/latex/mcm/main.tex`（本项目原创带编译期守卫装配模板） |
| 题号 | A–C（MCM）、D–F（ICM） |
| 经验数据 | 92 份 2022–2025 O 奖来源文档的聚合统计，其中 85 份成功文本提取 |
| 维护者策略 | `references/mcm_2027_compliance.md`，明确标注为非官方加严门槛 |

## 文件清单

| 文件 | 用途 | 加载阶段 |
|---|---|---|
| `current_rules.md` | COMAP 官方链接与 2027 规则基线 | stage 0/8/9 |
| `topic_specs.json` | A–F 题号体系与题型映射 | stage 1 |
| `rubric_overlay.json` | 美赛评分维度覆盖与五视角评审团 | stage 8/9 |
| `empirical.json` | 92 份来源 / 85 份提取的聚合观察分位与按题号分布 | stage 8/9 |
| `empirical_manifest.json` | 聚合统计 provenance 与可审计清单 | 文档参考 |
| `empirical_notes.md` | 整体/按年/按题号分布、高频方法族与解析局限 | 文档参考 |
| `winning_patterns.md` | 证据分层版高水平美赛写作模式（10 节） | stage 8 |
| `phrase_bank.md` | clean-room 英文学术写作支架与 Memo 句式 | stage 8 |
| `distilled_structures.md` | 蒸馏后的章节结构记忆与 A–F 题型画像 | 按需 / stage 8 |
| `distilled_formats.md` | 蒸馏后的公式、图注、表格、引用与英文版式规范 | 按需 / stage 8 |
| `distilled_naming.md` | 蒸馏后的英文模型命名变体与证据映射表 | 按需 / stage 3/8 |
| `anti_patterns.md` | 43 条美赛常见失败模式清单（A1–J3） | stage 9 |
| `abstract_template.md` | Page 1 Summary Sheet 与条件式 Letter/Memo 模板 | stage 8 |
| `paper_skeleton.md` | 25 页主解答自适应预算与四账骨架 | stage 8 |

## 数据边界

本目录只公开聚合统计和独立撰写的通用规则，不公开任何来源 PDF、OCR 文本、论文原句或私有队伍标识。新增来源均须遵守根目录 [`PROVENANCE.md`](../../PROVENANCE.md) 的许可核验与脱敏规则。
