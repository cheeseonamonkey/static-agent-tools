import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "shared"))
from code_graph import report


class GraphTests(unittest.TestCase):
    def test_languages(self):
        examples = {
            "a.js": 'import x from "x"; function f(x) { return g(x); }',
            "b.py": "from x import y\ndef f(x):\n return g(x)\n",
            "c.cs": "using System; class C { int F(int x) => G(x); }",
            "d.nim": "import strutils\nproc f(x:int):int = g(x)\n",
        }
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name, code in examples.items():
                (root / name).write_text(code)
            result = report(root, cleanup=True)
            self.assertEqual(len(result["files"]), 4)
            for f in result["files"]:
                self.assertFalse(f["parse_error"], f["file"])
                kinds = {e["kind"] for e in f["edges"]}
                self.assertTrue({"contains", "call_candidate", "import_syntax"} <= kinds, f)
                self.assertTrue(f["bodies"])

    def test_duplicates(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "a.py"
            p.write_text("def f(x):\n return x + g(x) + 1\ndef h(x):\n return x + g(x) + 1\ndef k(x):\n return x - g(x) + 1\n")
            r = report(p, cleanup=True)
            self.assertEqual(len(r["duplicate_candidates"]), 1)
            self.assertEqual(len(r["duplicate_candidates"][0]), 2)

    def test_parse_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "a.py"
            p.write_text("def broken(")
            self.assertTrue(report(p)["files"][0]["parse_error"])


if __name__ == "__main__":
    unittest.main()
