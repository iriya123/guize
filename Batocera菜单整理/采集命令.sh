#!/bin/bash
# Batocera 菜单整理：只读采集命令
# 在 Batocera SSH 终端执行；不会修改配置或 ROM。

echo "===== 重点系统游戏文件样本 ====="
for s in nes snes megadrive gba gb gbc nds n64 psx ps2 ps3 ps4 psp dreamcast saturn gamecube wii wiiu switch mame fbneo neogeo cps1 cps2 cps3 fds pcengine pcenginecd megacd naomi atomiswave model2 model3 xbox xbox360; do
    d="/userdata/roms/$s"
    [ -d "$d" ] || continue
    echo
    echo "----- $s -----"
    find "$d" -maxdepth 2 -type f ! -name gamelist.xml \
      ! -path '*/images/*' ! -path '*/videos/*' \
      ! -path '*/manuals/*' 2>/dev/null | head -8
done

echo
echo "===== 当前合集目录 ====="
find /userdata/system/configs/emulationstation/collections \
  -maxdepth 2 -type f -print 2>/dev/null
