
import os, tempfile, unittest
from src.paper_to_code import (parse_paper, extract_equations,
                               extract_hyperparameters, generate_code,
                               generate_checklist, write_package)
from src.demo import PAPER

class TestPaperToCode(unittest.TestCase):
    def setUp(self):
        self.parsed = parse_paper(PAPER)
    def test_title_and_sections(self):
        self.assertEqual(self.parsed["title"], "Tiny Attention for Sequence Classification")
        self.assertIn("method", self.parsed["sections"])
    def test_equations_extracted(self):
        eqs = extract_equations(PAPER)
        self.assertEqual(len(eqs), 2)
        self.assertTrue(any("softmax" in e for e in eqs))
    def test_hyperparameters_typed(self):
        hp = extract_hyperparameters(PAPER)
        self.assertEqual(hp["learning_rate"], 0.001)
        self.assertEqual(hp["batch_size"], 32)
        self.assertEqual(hp["epochs"], 12)
    def test_keywords_datasets_metrics(self):
        self.assertIn("attention", self.parsed["method_keywords"])
        self.assertEqual(self.parsed["datasets"], ["TinyNews"])
        self.assertIn("accuracy", self.parsed["metrics"])
    def test_generated_code_compiles_and_runs(self):
        code = generate_code(self.parsed)
        compile(code, "skeleton", "exec")
        ns = {}
        exec(compile(code.split("if __name__")[0], "skeleton", "exec"), ns)
        self.assertIn("Config", ns)
    def test_checklist_mentions_hyperparams(self):
        checklist = generate_checklist(self.parsed)
        self.assertIn("learning_rate = 0.001", checklist)
        self.assertIn("TinyNews", checklist)
    def test_write_package(self):
        with tempfile.TemporaryDirectory() as d:
            _, files = write_package(PAPER, d)
            for name in files:
                self.assertTrue(os.path.exists(os.path.join(d, name)))

if __name__ == "__main__":
    unittest.main()
