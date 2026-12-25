"""Execute the actual Lesson 17 notebook's offline tools against its sample project."""
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest


NOTEBOOK = Path(__file__).resolve().parent.parent / "task1-ai-agents" / "17-creating-local-ai-agents" / "code_samples" / "17-local-agent-foundry-local.ipynb"


class LocalAgentToolTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = TemporaryDirectory(prefix="nexa-agent-test-")
        previous = Path.cwd()
        try:
            os.chdir(cls.temp.name)
            cells = json.loads(NOTEBOOK.read_text(encoding="utf-8-sig"))["cells"]
            cls.ns = {}
            for index in (7, 8):
                source = "".join(cells[index]["source"])
                exec(compile(source, f"{NOTEBOOK.name}:cell{index}", "exec"), cls.ns)
            Path(cls.temp.name, "outside.txt").write_text("synthetic sentinel", encoding="utf-8")
        finally:
            os.chdir(previous)

    @classmethod
    def tearDownClass(cls):
        cls.temp.cleanup()

    def test_list_files(self):
        self.assertEqual(set(self.ns["list_files"]().split(", ")), {"auth.py", "utils.py"})

    def test_read_file(self):
        self.assertIn("def clamp", self.ns["read_file"]("utils.py"))

    def test_analyze_code(self):
        metrics = json.loads(self.ns["analyze_code"]("auth.py"))
        self.assertEqual((metrics["functions"], metrics["todos"]), (2, 1))
        print("Observed metrics:", metrics)

    def test_missing_file(self):
        self.assertEqual(self.ns["read_file"]("missing.txt"), "No such file: missing.txt")

    def test_outside_path_denied(self):
        self.assertIn("Access denied", self.ns["read_file"]("../outside.txt"))


if __name__ == "__main__":
    unittest.main()
