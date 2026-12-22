import json
from pathlib import Path
import unittest

import density as model


class TestAnalysis(unittest.TestCase):
    def setUp(self):
        self.sample = json.loads(Path(__file__).with_name('example.json').read_text(encoding="utf-8"))

    def test_example(self):
        self.assertEqual(model.analyze(self.sample), json.loads(Path(__file__).with_name("result.json").read_text()))

    def test_breaks_and_missing(self):
        r = model.analyze(self.sample)
        self.assertEqual(r["zones"]["A"]["band"],1)
        self.assertIsNone(r["zones"]["D"])
        self.assertEqual(r["duplicate_labels"]["north"],["A","C"])

    def test_invalid_area(self):
        self.sample["zones"][0][-1] = 0
        with self.assertRaises(ValueError):
            model.analyze(self.sample)


if __name__ == "__main__":
    unittest.main()
