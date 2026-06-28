#!/usr/bin/env python3
"""Tests for create_opener_plan.py"""

from __future__ import annotations

import unittest
import json
from pathlib import Path
from create_opener_plan import text_units, build_typing_events, PRESETS


class TestTextUnits(unittest.TestCase):
    def test_empty_string(self):
        units = text_units("")
        self.assertEqual(units, [])

    def test_all_clickable(self):
        units = text_units("abc")
        self.assertEqual(len(units), 3)
        for u in units:
            self.assertTrue(u["click"])
        self.assertEqual([u["visible_index"] for u in units], [0, 1, 2])

    def test_whitespace_no_click(self):
        units = text_units("a b")
        self.assertEqual(len(units), 3)
        self.assertFalse(units[1]["click"])
        self.assertEqual(units[1]["char"], " ")
        self.assertEqual(units[2]["visible_index"], 1)


class TestBuildTypingEvents(unittest.TestCase):
    def test_empty_text(self):
        typing, events, sfx, warnings = build_typing_events("", 0.0, 1.0, 10.0, -3.0)
        self.assertFalse(typing["enabled"])
        self.assertEqual(events, [])
        self.assertEqual(sfx, [])
        self.assertEqual(warnings, [])

    def test_simple_text(self):
        typing, events, sfx, warnings = build_typing_events("hi", 0.2, 0.9, 10.0, -3.0)
        self.assertTrue(typing["enabled"])
        self.assertEqual(len(events), 2)
        self.assertEqual(events[0]["char"], "h")
        self.assertEqual(events[1]["char"], "i")
        self.assertEqual(len(sfx), 2)
        self.assertAlmostEqual(typing["actual_cps"], 10.0)
        self.assertEqual(warnings, [])

    def test_cps_warning(self):
        # 10 chars in 0.5 seconds = 20 cps, exceeds 16 threshold -> warning
        typing, events, sfx, warnings = build_typing_events("abcdefghij", 0.0, 0.5, 10.0, 0.0)
        self.assertTrue(len(warnings) > 0)


class TestPresets(unittest.TestCase):
    def test_preset_exists(self):
        self.assertIn("micro", PRESETS)
        self.assertIn("standard", PRESETS)
        self.assertIn("slow", PRESETS)

    def test_preset_structure(self):
        for name, preset in PRESETS.items():
            self.assertIn("duration", preset)
            self.assertIn("beats", preset)
            self.assertGreater(preset["duration"], 0)
            for beat in preset["beats"]:
                self.assertEqual(len(beat), 3)
                self.assertIsInstance(beat[0], str)
                self.assertIsInstance(beat[1], (int, float))
                self.assertIsInstance(beat[2], (int, float))


if __name__ == "__main__":
    unittest.main()
