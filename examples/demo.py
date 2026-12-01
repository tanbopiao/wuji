#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""无极引擎示例：动静之机最小演示。"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                ".."))

from wuji_engine import WuJiEngine


def main():
    wj = WuJiEngine()
    print("初态（无极）：", wj.state())
    wj.stir("动而生阳")
    wj.settle("静而生阴")
    wj.stir("静极复动")
    print("现态：", wj.state(), "｜动静周期：", wj.cycles())
    print("链检：", wj.verify_chain())
    print("封印：", wj.seal()[:16], "…")
    print("验签：", wj.verify())


if __name__ == "__main__":
    main()
