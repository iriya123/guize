#!/usr/bin/env python3
# Batocera FC / FC hack missing ROM hash collector
# Reads local ROM files only; does not upload or modify any ROM.
import os, csv, hashlib, zipfile, zlib

ROOT = "/userdata/roms/nes"
PATHS = [
  "FC/世界之梦1.zip",
  "FC/乒乓球.zip",
  "FC/卡林之剑.zip",
  "FC/圣剑除魔.zip",
  "FC/泪之仓库番 特别版.zip",
  "FC/磁片之城.zip",
  "FC/职业高尔夫球手 猿.zip",
  "FC/谜之村雨城英译版.zip",
  "FC hack/1943.zip",
  "FC hack/1944.zip",
  "FC hack/彩虹岛.zip",
  "FC hack/超级马里奥1闪光无敌.zip",
  "FC hack/超级马里奥水管工.zip",
  "FC hack/热血高校躲避球.zip",
  "FC hack/热血物语汉化版.zip",
  "FC hack/坦克大战半屏.zip",
  "FC hack/雪人兄弟汉化版.zip"
]
OUT = "/userdata/system/FC_missing_hashes_20261209.csv"
FIELDS = ["相对路径","文件名","ZIP内部文件名","完整大小","完整CRC32","完整SHA1","完整MD5","识别NES文件头","去头后大小","去头后CRC32","去头后SHA1","去头后MD5","异常备注"]

def digest(data):
    return (len(data), "%08X" % (zlib.crc32(data) & 0xffffffff),
            hashlib.sha1(data).hexdigest().upper(),
            hashlib.md5(data).hexdigest().upper())

rows = []
for rel in PATHS:
    path = os.path.join(ROOT, rel)
    if not os.path.isfile(path):
        rows.append([rel, os.path.basename(rel), "", "", "", "", "", "", "", "", "", "", "文件不存在"])
        continue
    try:
        with open(path, "rb") as f:
            raw = f.read()
        inner = os.path.basename(rel)
        payload = raw
        # Support actual ZIP archives as well as raw NES files carrying a .zip suffix.
        if raw[:2] == b"PK":
            try:
                with zipfile.ZipFile(path, "r") as z:
                    candidates = [n for n in z.namelist() if not n.endswith("/") and n.lower().endswith((".nes", ".unf", ".unif"))]
                    if candidates:
                        inner = candidates[0]
                        payload = z.read(inner)
                    else:
                        raise ValueError("ZIP内未找到NES/UNF ROM")
            except zipfile.BadZipFile:
                pass
        size, crc, sha1, md5 = digest(payload)
        has_header = len(payload) >= 16 and payload[:4] == b"NES\\x1a"
        body = payload[16:] if has_header else payload
        bsize, bcrc, bsha1, bmd5 = digest(body)
        note = "" if has_header else "未识别标准16字节iNES头；去头字段按原始内容计算"
        rows.append([rel, os.path.basename(rel), inner, size, crc, sha1, md5,
                     "是" if has_header else "否", bsize, bcrc, bsha1, bmd5, note])
    except Exception as e:
        rows.append([rel, os.path.basename(rel), "", "", "", "", "", "", "", "", "", "", "读取失败: " + str(e)])

with open(OUT, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(FIELDS)
    w.writerows(rows)
print("完成：%d条；成功：%d条；缺失/失败：%d条" % (
    len(rows), sum(1 for r in rows if r[3] != ""), sum(1 for r in rows if r[3] == "")))
print("结果文件：" + OUT)
print("请把这个CSV内容发回聊天；不要上传ROM文件。")
