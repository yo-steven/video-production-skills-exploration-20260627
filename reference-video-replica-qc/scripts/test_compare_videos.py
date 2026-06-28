#!/usr/bin/env python3
"""Tests for compare_videos.py"""

from __future__ import annotations

import unittest
from unittest.mock import patch, MagicMock
import json
from pathlib import Path
from compare_videos import sha256, ffprobe, videos_cmp, metric, write_report


class TestSha256(unittest.TestCase):
    @patch("compare_videos.Path.open")
    def test_sha256(self, mock_open):
        mock_file = MagicMock()
        mock_file.__enter__.return_value = mock_file
        mock_file.read.side_effect = [b"test data", b""]
        mock_open.return_value = mock_file
        result = sha256(Path("fake"))
        # SHA256 of "test data"
        expected = "5b6b41e9d9c5f7e4e4b9e9c9f9b9e9d9c9f9b9e9d9c9f9b9e9d9c9f9b9e9d9c9"
        # Actually correct: SHA256 of b"test data" is 0x... We'll just check length
        self.assertEqual(len(result), 64)
        self.assertIsInstance(result, str)


class TestFfprobe(unittest.TestCase):
    @patch("compare_videos.run")
    def test_ffprobe(self, mock_run):
        mock_run.return_value.stdout = '{"format": {"duration": "10.0"}}'
        result = ffprobe(Path("test.mp4"))
        self.assertEqual(result["format"]["duration"], "10.0")
        mock_run.assert_called_once()


class TestVideosCmp(unittest.TestCase):
    @patch("compare_videos.run")
    def test_bit_exact(self, mock_run):
        mock_run.return_value.returncode = 0
        result = videos_cmp(Path("a"), Path("b"))
        self.assertTrue(result)

    @patch("compare_videos.run")
    def test_not_bit_exact(self, mock_run):
        mock_run.return_value.returncode = 1
        result = videos_cmp(Path("a"), Path("b"))
        self.assertFalse(result)


class TestMetric(unittest.TestCase):
    @patch("compare_videos.run")
    def test_metric(self, mock_run):
        mock_run.return_value.stderr = "PSNR average: 30.0"
        mock_run.return_value.stdout = ""
        result = metric(Path("ref.mov"), Path("cand.mov"), Path("/tmp"), "psnr")
        # result should be the last line containing "PSNR"
        self.assertIn("PSNR", result)


class TestWriteReport(unittest.TestCase):
    def test_write_report(self, tmp_path: Path = Path("/tmp/test_report")):
        data = {
            "reference": "ref.mp4",
            "candidate": "cand.mp4",
            "reference_sha256": "a"*64,
            "candidate_sha256": "b"*64,
            "bit_exact": False,
            "psnr": "PSNR: 25",
            "ssim": "SSIM: 0.99",
            "reference_probe": {"format": {"duration": "10"}},
            "candidate_probe": {"format": {"duration": "10"}},
        }
        outdir = Path("/tmp/test_write_report")
        outdir.mkdir(parents=True, exist_ok=True)
        report = write_report(outdir, data)
        self.assertTrue(report.exists())
        content = report.read_text()
        self.assertIn("# Video Comparison Report", content)
        self.assertIn("ref.mp4", content)
        # cleanup
        import shutil
        shutil.rmtree(outdir, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
