# Batocera 游戏系列识别结果（初版）

- 输入元数据记录：6,691
- 标题关键词命中：1,706
- 未自动归类：4,985
- 候选系列：100

## 文件
- `series_candidates.csv`：逐游戏系列候选（标题关键词命中）。
- `series_summary.csv`：系列数量和覆盖平台。
- `series_unmatched.csv`：未自动归类的完整清单，保留名称和描述供复核。
- `series_review_notes.md`：误判风险与复核重点。
- `series_collection_plan.md`：系列集合菜单落地建议。

## 方法与边界
只按标题中明确出现的系列关键词归类；描述不单独触发归类。命中结果仍需复核，尤其是短词及跨平台中文译名。不会改动 ROM、gamelist.xml 或设备配置。
