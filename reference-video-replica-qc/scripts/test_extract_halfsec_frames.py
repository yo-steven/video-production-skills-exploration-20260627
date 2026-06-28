#!/usr/bin/env python3
"""Tests for extract_halfsec_frames.py"""

from __future__ import annotations

import unittest
from unittest.mock import patch, MagicMock
from pathlib import Path
from extract_halfsec_frames import duration, safe_time, make_contact_sheet


class TestDuration(unittest.TestCase):
    @patch("extract_halfsec_frames.run")
    def test_duration(self, mock_run):
        mock_run.return_value = "12.5"
        result = duration(Path("test.mp4"))
        self.assertEqual(result, 12.5)


class TestSafeTime(unittest.TestCase):
    def test_safe_time(self):
        self.assertEqual(safe_time(0.5), "0_5")
        self.assertEqual(safe_time(12.0), "12_0")


class TestMakeContactSheet(unittest.TestCase):
    @patch("extract_halfsec_frames.Image")
    @patch("extract_halfsec_frames.ImageDraw")
    @patch("extract_halfsec_frames.ImageFont")
    def test_make_contact_sheet_no_frames(self, mock_font, mock_draw, mock_image):
        result = make_contact_sheet([], Path("out.jpg"), 3, "test")
        self.assertFalse(result)

    @patch("extract_halfsec_frames.Image")
    @patch("extract_halfsec_frames.ImageDraw")
    @patch("extract_halfsec_frames.ImageFont")
    def test_make_contact_sheet_success(self, mock_font, mock_draw, mock_image):
        mock_img = MagicMock()
        mock_img.size = (100, 100)
        mock_img.convert.return_value = mock_img
        mock_image.open.return_value = mock_img
        mock_image.new.return_value = MagicMock()
        mock_image.alpha_composite.return_value = mock_img
        mock_font_path = MagicMock()
        mock_font_path.exists.return_value = True
        # We'll just test that it doesn't crash
        result = make_contact_sheet([Path("f1.jpg"), Path("f2.jpg")], Path("out.jpg"), 3, "test")
        # Since we mocked Image, it should return True
        self.assertTrue(result)


if __name__ == "__main__":
    unittest.main()
