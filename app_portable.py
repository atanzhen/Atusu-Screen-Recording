# -*- coding: utf-8 -*-
"""ATUSU 录屏 - 文件夹版入口（onedir + 内置 ffmpeg）。

整个文件夹一起拷贝即可运行。与单文件版不同，本入口不设 ATUSU_SINGLEFILE，
因此：
  · 界面版本标识显示「文件夹版」；
  · 默认保存目录为「视频\\ATUSU录屏」而不是磁盘优先目录；
  · 配置与记录仍写在 %APPDATA%\\atusuRecorder，与其它版本共用。

只设 ATUSU_PACKED_FFMPEG，表示 ffmpeg 已随文件夹一起分发，可直接输出 MP4。
"""

import os
import sys

os.environ["ATUSU_PACKED_FFMPEG"] = "1"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import app  # noqa: E402

if __name__ == "__main__":
    app.main()
