#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""无极引擎测试：无极初态 / 极性交替 / 失机驳回 / 链式留痕 / 封印验签。"""

import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from wuji_engine import (INITIAL, JiError, TamperError, WuJiEngine, YANG, YIN)


class TestWuJi(unittest.TestCase):
    def test_a1_initial_wuji(self):
        wj = WuJiEngine()
        self.assertEqual(wj.state(), INITIAL)

    def test_a2_first_stir_allowed(self):
        """无极而太极：首变可动。"""
        wj = WuJiEngine()
        wj.stir("初动")
        self.assertEqual(wj.state(), YANG)

    def test_a3_first_settle_allowed(self):
        """无极而太极：首变亦可静。"""
        wj = WuJiEngine()
        wj.settle("初静")
        self.assertEqual(wj.state(), YIN)

    def test_a4_double_stir_rejected(self):
        """动极而静：动中复动即失机。"""
        wj = WuJiEngine()
        wj.stir("初动")
        with self.assertRaises(JiError):
            wj.stir("复动")

    def test_a5_double_settle_rejected(self):
        """静极复动：静中复静即失机。"""
        wj = WuJiEngine()
        wj.settle("初静")
        with self.assertRaises(JiError):
            wj.settle("复静")

    def test_a6_alternation_invariant(self):
        """动静交替：动→静→动→静 全程无失机。"""
        wj = WuJiEngine()
        seq = [wj.stir("一"), wj.settle("二"), wj.stir("三"), wj.settle("四")]
        self.assertEqual(len(set(seq)), 4)
        self.assertEqual(wj.state(), YIN)

    def test_a7_cycle_count(self):
        wj = WuJiEngine()
        wj.stir("一")
        wj.settle("二")
        wj.stir("三")
        self.assertEqual(wj.cycles(), 1)

    def test_a8_changes_append_only(self):
        wj = WuJiEngine()
        wj.stir("初动")
        before = len(wj.changes())
        wj.settle("复静")
        history = wj.changes()
        self.assertEqual(len(history), before + 1)
        self.assertEqual(history[0]["cause"], "初动")

    def test_a9_chain_linked(self):
        """链式留痕：每变指纹含前变指纹。"""
        wj = WuJiEngine()
        wj.stir("一")
        wj.settle("二")
        changes = wj.changes()
        self.assertEqual(changes[1]["prev"], changes[0]["digest"])
        self.assertTrue(wj.verify_chain()["ok"])

    def test_a10_chain_tamper_detected(self):
        """断链现形：私改任一变，链检必破。"""
        wj = WuJiEngine()
        wj.stir("一")
        wj.settle("二")
        wj._changes[0]["cause"] = "私改"
        self.assertFalse(wj.verify_chain()["ok"])

    def test_a11_seal_verify_ok(self):
        wj = WuJiEngine()
        wj.stir("一")
        wj.settle("二")
        wj.seal()
        self.assertTrue(wj.verify()["ok"])

    def test_a12_seal_then_change_tamper_visible(self):
        wj = WuJiEngine()
        wj.stir("一")
        wj.seal()
        with self.assertRaises(TamperError):
            wj.settle("封后变")

    def test_a13_tamper_detected_by_verify(self):
        wj = WuJiEngine()
        wj.stir("一")
        wj.seal()
        wj._state = "私改"
        self.assertFalse(wj.verify()["ok"])

    def test_a14_ledger_roundtrip(self):
        """台账落盘：重启后态/史/封印全量可复。"""
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "ledger.json")
            wj = WuJiEngine(path)
            wj.stir("一")
            wj.settle("二")
            wj.seal()
            wj2 = WuJiEngine(path)
            self.assertEqual(wj2.state(), YIN)
            self.assertEqual(wj2.changes(), wj.changes())
            self.assertTrue(wj2.verify()["ok"])

    def test_a15_safe_mode_blocks_write(self):
        wj = WuJiEngine()
        wj.safe_mode(True)
        self.assertTrue(wj.is_safe())
        with self.assertRaises(Exception):
            wj.stir("安全态妄动")

    def test_a16_ledger_reload_keeps_invariant(self):
        """台账防御：重启加载后极性交替约束仍然生效。"""
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "ledger.json")
            wj = WuJiEngine(path)
            wj.stir("一")
            wj2 = WuJiEngine(path)
            self.assertEqual(wj2.state(), YANG)
            with self.assertRaises(JiError):
                wj2.stir("动中复动")
            wj2.settle("动极而静")
            self.assertEqual(wj2.state(), YIN)


if __name__ == "__main__":
    unittest.main()
