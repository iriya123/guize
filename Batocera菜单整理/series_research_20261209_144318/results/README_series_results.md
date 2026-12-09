# Batocera 游戏系列识别结果（复核版）

- 元数据输入记录：6,691
- 初步标题命中：1,706 条
- 未自动归类：4,985 条
- 候选归属类别：100（含待核实关键词类别）
- 当前高歧义人工复核清单：97 条

## 文件
- `series_candidates.csv`：第一轮单标签关键词候选，保留原始结果。
- `series_summary.csv`：第一轮系列计数。
- `series_unmatched.csv`：未自动归类的完整清单。
- `series_candidates_review.csv`：复核后的多系列候选，含命中词、复核状态及原因；同一游戏可同时归属多个明确系列。
- `series_summary_review.csv`：复核后多系列计数及平台分布。
- `series_manual_review.csv`：97条高歧义条目，需人工确认。
- `series_review_notes.md`：误判风险和复核边界。
- `series_corrections_log.md`：本轮修正记录。
- `series_collection_plan.md`：系列集合菜单落地建议。

## 方法与边界
本轮基于标题关键词进行识别与规则修正，不等同于逐条查阅官方资料。已修复“007”数字子串误命中，并将宽泛词条目分离待核实；交叉作品保留多系列标签。标记为“标题明确命中（待抽检）”仍建议抽样检查后再导入 Batocera Collections。

不会改动 ROM、原始 gamelist.xml 或设备配置。
