# Batocera 菜单整理项目

## 目标
统一整理 Batocera V43.1 的 EmulationStation 主界面与全部系统内游戏列表。项目进度保存在本目录，不与 FC ROM 版本核查项目混用。

## 当前原则
- 先盘点、后规划、再修改。
- 不删除 ROM，不移动 ROM，不覆盖 gamelist.xml。
- 不因单个文件或占位文件而判断系统有可玩游戏。
- 不隐藏用户已有的有效系统，先形成清单并确认。
- 每次修改前备份配置，修改后检查 XML 和菜单启动情况。
- 仅调整菜单显示、系统分类/排序、合集、游戏列表展示；不碰显示输出、音频、启动器等无关配置。

## 文件索引
- [当前状态与已知数据](当前状态.md)
- [Batocera 只读采集命令](采集命令.sh)
- 后续新增：系统分类清单、隐藏/保留建议、排序方案、变更记录、回滚记录。

## 当前进度
- [x] 创建项目目录与进度文件
- [x] 记录用户提供的 EmulationStation 配置
- [x] 记录用户提供的系统目录与文件/清单统计
- [ ] 收集重点系统实际文件样本
- [ ] 盘点自动合集与自定义合集
- [ ] 确认系统分组与主界面排列
- [ ] 确认隐藏/保留系统
- [ ] 备份并实施菜单配置
- [ ] 验证菜单显示与游戏启动

## 参考
- Batocera 自定义系统配置：https://wiki.batocera.org/emulationstation:customize_systems
- Batocera 游戏合集设置：https://wiki.batocera.org/game_collection_settings
- EmulationStation 系统定义说明：https://github.com/batocera-linux/batocera-emulationstation/blob/master/SYSTEMS.md
