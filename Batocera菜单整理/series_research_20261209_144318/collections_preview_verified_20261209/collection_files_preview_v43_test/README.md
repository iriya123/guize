# Batocera V43.1 精确系列合集测试包

本目录包含 11 个精确名单版合集文件（静态 custom-*.cfg），共 51 条游戏路径。每行使用 Batocera 收藏夹文档示例中的绝对 ROM 路径格式。

**重要：仅供兼容性测试，尚未部署到设备。** Batocera 官方文档已将静态自定义合集标记为弃用，并推荐动态合集。动态合集按元数据筛选，不能保证表达本项目人工确认的逐条精确名单。因此本包仅作为在大帅版 V43.1 上验证是否仍兼容的备选；验证前不要复制覆盖现有 collections 目录。

## 文件
- custom-ultraman.cfg — 奥特曼系列（3 条）
- custom-eightman.cfg — 八超人系列（2 条）
- custom-haohuangdalu.cfg — 霸王大陆系列（6 条）
- custom-gowcaizer.cfg — 超人学园钢帝王系列（2 条）
- custom-shubibinman.cfg — 改造超人系列（3 条）
- custom-yokoyama_sangokushi.cfg — 横山光辉三国志系列（2 条）
- custom-pulseman.cfg — 脉冲超人系列（2 条）
- custom-paaman.cfg — 帕门系列（2 条）
- custom-koei_sangokushi.cfg — 三国志系列（15 条）
- custom-tenchi_wo_kurau.cfg — 吞食天地系列（12 条）
- custom-dc_superman.cfg — DC超人系列（2 条）

## 路径验证
51 条路径均已与 GitHub 库存 TSV 按系统名和相对路径精确匹配。此检查不等于设备当前文件实时存在或游戏启动测试。

## 建议的安全测试
1. 在设备上只读检查 /userdata/system/configs/emulationstation/collections/ 中现有文件，并先备份目录。
2. 先只复制一个合集文件测试菜单是否出现、游戏是否能打开。
3. 若不识别或出现异常，删除本次新增的测试文件并重启 EmulationStation；不要修改 gamelist.xml 或系统分组文件。
4. 只有单个合集验证成功后，才考虑复制其余 10 个文件。

官方说明：https://wiki.batocera.org/game_collection_settings
