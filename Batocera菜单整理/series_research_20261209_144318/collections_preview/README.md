# 已确认系列合集预览（设备端路径核验）

生成日期：2026-12-09

## 结果
- 已确认归属：69 条候选关联。
- 与 ROM 库存按 system + relative_path 精确匹配且 in_gamelist=yes：57 条。
- 生成合集：16 个。
- 未通过路径校验：12 条，未写入合集。
- 合集内容使用 Batocera 绝对 ROM 路径，每行一款游戏；仅生成 GitHub 预览文件，不写入设备。

## 合集文件
- custom-吞食天地.cfg（12 款）
- custom-八超人.cfg（2 款）
- custom-DC超人.cfg（2 款）
- custom-奥特曼.cfg（3 款）
- custom-打击者1945.cfg（1 款）
- custom-超人学园钢帝王.cfg（2 款）
- custom-超人特攻队.cfg（1 款）
- custom-脉冲超人.cfg（2 款）
- custom-三国志.cfg（16 款）
- custom-霸王大陆.cfg（6 款）
- custom-地球超人.cfg（1 款）
- custom-194X.cfg（1 款）
- custom-三国志曹操传.cfg（1 款）
- custom-帕门.cfg（2 款）
- custom-改造超人.cfg（3 款）
- custom-横山光辉三国志.cfg（2 款）

## 未通过路径校验的 12 条
- fbneo/FBNEO ACT hack/wof.zip → 吞食天地系列
- gba/三国志 孔明传.zip → 三国志系列
- gba/三国志 英杰传.zip → 三国志系列
- gba/三国志.zip → 三国志系列
- nds/三国志1.nds → 三国志系列
- nds/三国志2.nds → 三国志系列
- nds/三国志大战 天.nds → 三国志大战系列
- nds/三国志大战.nds → 三国志大战系列
- ps2/三国志战记.chd → 三国志系列
- ps2/三国志战记2.chd → 三国志系列
- psx/PS1/百事超人 汉化版.chd → 百事超人系列
- wii/三国志11 威力加强版 中文语音版.wbfs → 三国志系列

这些记录可能是库存采集版本差异、路径写法不一致或文件已变动；不能直接补造路径。需在设备端再次检查文件是否存在后再纳入。

## 注意
本目录是预览/部署候选，不代表已启用。部署前应备份 /userdata/system/configs/emulationstation/collections/，再复制需要的 custom-*.cfg 文件；不要覆盖现有同名合集。Batocera 官方文档说明静态自定义合集文件存放于该目录，文件内容为 ROM 完整路径。参考：https://wiki.batocera.org/game_collection_settings
