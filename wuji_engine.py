#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
无极 · WuJi Engine V1.0
「无极而太极，动静之机」的可执行化：动静交替状态机内核。

定位（诚实声明，不装）：
  - 本模块把"无极·动静之机"落为动静交替状态机：
    初态无极（UNDIFFERENTIATED），未分动静，首变可动可静（无极而太极）；
    静极复动：唯静可 stir 生阳；动极而静：唯动可 settle 生阴；
    极性交替是不变量，同极相连即"失机"驳回（JiError）；
    每一变留痕且链式哈希（本变指纹含前变指纹），私改任一变即断链现形；
    全史 sha256 封印，篡改现形；safe_mode 只读。
  - 无极的神话叙事是文化表达；本模块实现的是极性交替与链式留痕结构，
    不声称宇宙本体可被代码执行。守理不执象，明道以化形。

依赖：Python >= 3.7 标准库，零第三方依赖
运行： python3 wuji_engine.py
"""

import hashlib
import json
import os

__version__ = "1.0"


def _sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _canon(obj) -> str:
    return json.dumps(obj, sort_keys=True, ensure_ascii=False)


class WuJiError(Exception):
    """动静之机违规基类。"""


class JiError(WuJiError):
    """失机：极性交替被破坏（静复静、动复动，或已极再变）。"""


class TamperError(WuJiError):
    """篡改现形：封印后变史被私改，或封印后仍求变。"""


INITIAL = "无极"
YANG = "动"
YIN = "静"


class WuJiEngine:
    """动静之机引擎：无极初态 → 极性交替（stir/settle）→ 链式留痕 → 封印验签。"""

    def __init__(self, ledger_path: str = None):
        self._state = INITIAL      # 无极 | 动 | 静
        self._changes = []         # 变史 append-only，链式哈希
        self._seal = None
        self._safe = False
        self._ledger_path = ledger_path
        if ledger_path and os.path.exists(ledger_path):
            with open(ledger_path, "r", encoding="utf-8") as f:
                state = json.load(f)
            self._state = state.get("state", INITIAL)
            self._changes = state.get("changes", [])
            self._seal = state.get("seal")
            self._safe = state.get("safe", False)

    def _flush(self):
        if not self._ledger_path:
            return
        state = {"state": self._state, "changes": self._changes,
                 "seal": self._seal, "safe": self._safe}
        with open(self._ledger_path, "w", encoding="utf-8") as f:
            json.dump(state, f, ensure_ascii=False, indent=1)

    def _check_mutable(self):
        if self._seal is not None:
            raise TamperError("封印之后不得再变（动静已定，太和乃成）")
        if self._safe:
            raise WuJiError("safe_mode 只读，禁止变更")

    def _record(self, polarity: str, cause: str) -> str:
        prev = self._changes[-1]["digest"] if self._changes else "Ω₀"
        digest = _sha(_canon({"prev": prev, "polarity": polarity,
                              "cause": cause}))
        self._changes.append({"polarity": polarity, "cause": cause,
                              "prev": prev, "digest": digest})
        self._state = polarity
        self._flush()
        return digest

    # ---------- 动静之机（极性交替） ----------
    def stir(self, cause: str) -> str:
        """静极复动：唯静（或无极初态）可动，生阳一变。"""
        self._check_mutable()
        if self._state == YANG:
            raise JiError("失机：动极而静，动中复动")
        return self._record(YANG, cause)

    def settle(self, cause: str) -> str:
        """动极而静：唯动（或无极初态）可静，生阴一变。"""
        self._check_mutable()
        if self._state == YIN:
            raise JiError("失机：静极复动，静中复静")
        return self._record(YIN, cause)

    # ---------- 只读视图 ----------
    def state(self) -> str:
        return self._state

    def cycles(self) -> int:
        """动静周期数：一对动+静记一周期。"""
        yangs = sum(1 for c in self._changes if c["polarity"] == YANG)
        yins = sum(1 for c in self._changes if c["polarity"] == YIN)
        return min(yangs, yins)

    def changes(self) -> list:
        return list(self._changes)

    def verify_chain(self) -> dict:
        """链式自检：逐变重算指纹，断链即现形。"""
        prev = "Ω₀"
        for i, c in enumerate(self._changes):
            expect = _sha(_canon({"prev": prev, "polarity": c["polarity"],
                                  "cause": c["cause"]}))
            if c["prev"] != prev or c["digest"] != expect:
                return {"ok": False, "reason": "第 %d 变断链" % (i + 1)}
            prev = c["digest"]
        return {"ok": True, "reason": None}

    # ---------- 封印验签 ----------
    def _fingerprint(self) -> str:
        return _sha(_canon({"state": self._state, "changes": self._changes}))

    def seal(self) -> str:
        if self._safe:
            raise WuJiError("safe_mode 只读，禁止封印")
        self._seal = self._fingerprint()
        self._flush()
        return self._seal

    def verify(self) -> dict:
        if self._seal is None:
            return {"ok": False, "reason": "未封印"}
        ok = self._fingerprint() == self._seal
        return {"ok": ok, "reason": None if ok else "变史已破，篡改现形"}

    def safe_mode(self, on: bool) -> bool:
        self._safe = bool(on)
        self._flush()
        return self._safe

    def is_safe(self) -> bool:
        return self._safe


if __name__ == "__main__":
    wj = WuJiEngine()
    print("初态：", wj.state())
    wj.stir("动而生阳")
    wj.settle("静而生阴")
    wj.stir("复动")
    print("现态：", wj.state(), "｜周期：", wj.cycles())
    print("链检：", wj.verify_chain())
    print("封印：", wj.seal()[:16], "…")
    print("验签：", wj.verify())
