#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""无极 CLI：self 六断言自检 + demo 动静之机演示。"""

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from wuji_engine import (INITIAL, JiError, TamperError, WuJiEngine, YANG, YIN)


def self_check():
    """六断言：初态无极/首变两可/失机驳回/断链现形/封印现形/验签。"""
    wj = WuJiEngine()
    assert wj.state() == INITIAL, "A1 初态非无极"
    wj.stir("初动")
    wj2 = WuJiEngine()
    wj2.settle("初静")
    assert wj.state() == YANG and wj2.state() == YIN, "A2 首变两可失败"
    try:
        wj.stir("动中复动")
        raise AssertionError("A3 失机未拒")
    except JiError:
        pass
    wj.settle("动极而静")
    wj._changes[0]["cause"] = "私改"
    assert not wj.verify_chain()["ok"], "A4 断链未现形"
    wj3 = WuJiEngine()
    wj3.stir("一")
    wj3.seal()
    try:
        wj3.settle("封后变")
        raise AssertionError("A5 封印后变未现形")
    except TamperError:
        pass
    assert wj3.verify()["ok"] is True, "A6 验签失败"
    print("self 6/6 断言通过")


def demo():
    wj = WuJiEngine()
    print("初态：", wj.state())
    wj.stir("动而生阳")
    wj.settle("静而生阴")
    wj.stir("静极复动")
    wj.settle("动极而静")
    print("变史极性：", " → ".join(["无极"] + [c["polarity"]
                                              for c in wj.changes()]))
    print("动静周期：", wj.cycles())
    print("链检：", wj.verify_chain())
    print("封印：", wj.seal()[:16], "…")
    print("验签：", wj.verify())
    wj._changes[1]["cause"] = "私改"
    print("断链核验：", wj.verify_chain())


if __name__ == "__main__":
    if "--self" in sys.argv:
        self_check()
    else:
        demo()
