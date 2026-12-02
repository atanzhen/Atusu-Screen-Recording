# -*- coding: utf-8 -*-
"""生成 PyInstaller 用的 version_info.txt（写入 exe「属性 → 详细信息」）。

三个打包版本（整合版 / 单文件版 / 文件夹版）共用同一份版本号与版权年份，
只有「文件说明」与「原始文件名」按版本区分，避免三份 spec 里各写一份容易改漏。
"""

import datetime
import os

# 版本文案：edition -> (文件说明, 原始文件名, 备注)
EDITIONS = {
    "packed": (
        "ATUSU 录屏 - 屏幕录制工具（整合版）",
        "ATUSU录屏_整合版.exe",
        "屏幕录制 / 系统声音 / 内置 ffmpeg",
    ),
    "onefile": (
        "ATUSU 录屏 - 屏幕录制工具（单文件版）",
        "ATUSU录屏_单文件版.exe",
        "屏幕录制 / 系统声音 / 单文件免安装",
    ),
    "folder": (
        "ATUSU 录屏 - 屏幕录制工具（文件夹版）",
        "ATUSU录屏_文件夹版.exe",
        "屏幕录制 / 系统声音 / 内置 ffmpeg 与运行库",
    ),
}

_TEMPLATE = """VSVersionInfo(
  ffi=FixedFileInfo(
    filevers={ver},
    prodvers={ver},
    mask=0x3f,
    flags=0x0,
    OS=0x40004,
    fileType=0x1,
    subtype=0x0,
    date=(0, 0)
  ),
  kids=[
    StringFileInfo([
      StringTable('080404b0', [
        StringStruct('CompanyName', 'ATUSU'),
        StringStruct('FileDescription', '{desc}'),
        StringStruct('FileVersion', '{app}'),
        StringStruct('InternalName', 'ATUSUScreenRecorder'),
        StringStruct('LegalCopyright', 'Copyright (C) {year} ATUSU. All rights reserved.'),
        StringStruct('OriginalFilename', '{fname}'),
        StringStruct('ProductName', 'ATUSU 录屏'),
        StringStruct('ProductVersion', '{app}'),
        StringStruct('Comments', '{comment}'),
        StringStruct('LegalTrademarks', 'ATUSU')
      ])
    ]),
    VarFileInfo([VarStruct('Translation', [2052, 1200])])
  ]
)
"""


def write_version_info(path, version, edition="packed"):
    """把版本资源写到 path，返回该路径（供 EXE(version=...) 使用）。"""
    desc, fname, comment = EDITIONS[edition]
    ver = tuple(int(x) for x in version.split("."))
    ver = ver + (0,) * (4 - len(ver))
    d = os.path.dirname(path)
    if d:
        try:
            os.makedirs(d, exist_ok=True)
        except Exception:
            pass
    with open(path, "w", encoding="utf-8") as f:
        f.write(_TEMPLATE.format(ver=ver, app=version, year=datetime.date.today().year,
                                desc=desc, fname=fname, comment=comment))
    return path
