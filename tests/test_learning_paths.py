#!/usr/bin/env python3
"""learning_paths.py 按分类代码从词表查学习笔记的文件夹。"""
import importlib.util
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "learning_paths.py"
SPEC = importlib.util.spec_from_file_location("learning_paths", SCRIPT)
MOD = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MOD)


class LearningPathsTests(unittest.TestCase):
    def test_root_and_category_come_from_vocab(self):
        with tempfile.TemporaryDirectory() as directory:
            vault = Path(directory)
            (vault / "LLM Wiki/rules").mkdir(parents=True)
            (vault / "LLM Wiki/rules/词表.yaml").write_text(
                "categories:\n- code: learning-ai\n  name: 学\n  path: wiki/别处/学\n"
                "- code: learning-ai-x\n  name: X\n  path: wiki/别处/学/X\n", encoding="utf-8")
            result = MOD.plan(vault, subject="X", course="书", chapter="第1章", date="2026-11-09")
            self.assertEqual(result["knowledge_root"], str(vault.resolve() / "LLM Wiki/wiki/别处/学"))
            self.assertEqual(result["category"], "learning-ai-x")
            self.assertTrue(result["note"].endswith("wiki/别处/学/X/书-第1章-2026-11-09.md"))
            self.assertIsNone(MOD.plan(vault, subject="Y")["category"])
            self.assertFalse((vault / "LLM Wiki/wiki").exists())

    def test_plain_folder_without_vocab_still_works(self):
        with tempfile.TemporaryDirectory() as directory:
            result = MOD.plan(directory, subject="X")
            self.assertNotIn("category", result)
            self.assertTrue(result["notes_dir"].endswith("学习/AI学习/X"))


if __name__ == "__main__":
    unittest.main()
