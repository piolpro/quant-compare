import tempfile
import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from quant_compare.core import compare_files, infer_quant, markdown_table, merge_benchmarks

class QuantTests(unittest.TestCase):
    def test_infer_quant(self):
        self.assertEqual(infer_quant("model-Q4_K_M.gguf"), "q4_k_m")
        self.assertEqual(infer_quant("model.bin"), "unknown")

    def test_compare_and_table(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp, "model-q8_0.gguf")
            path.write_bytes(b"x" * 1024)
            rows = compare_files([str(path)])
            self.assertEqual(rows[0]["quantization"], "q8_0")
            self.assertIn("q8_0", markdown_table(rows))

    def test_merge(self):
        row = {"file":"model-q4.gguf"}
        merged = merge_benchmarks([row], [{"name":"model-q4", "summary":{"tokens_per_second_mean":20,"ttft_p50":.2}}])
        self.assertEqual(merged[0]["tokens_per_second"], 20)

    def test_embedded_substrings_are_not_quant_tags(self):
        self.assertEqual(infer_quant("iq2_xxs.gguf"), "unknown")
        self.assertEqual(infer_quant("myf16model-Q5_K_M.gguf"), "q5_k_m")
        self.assertEqual(infer_quant("model_BF16.gguf"), "bf16")

if __name__ == "__main__":
    unittest.main()
