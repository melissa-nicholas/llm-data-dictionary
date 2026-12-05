import json
import unittest
from dictionary import parse_dictionary

class DictionaryTests(unittest.TestCase):
    def test_reorders_columns(self):
        rows = [{"column": name, "suggested_name": name, "description": "Draft"} for name in ["b", "a"]]
        self.assertEqual([r["column"] for r in parse_dictionary(json.dumps({"columns": rows}), ["a", "b"])], ["a", "b"])

    def test_rejects_missing_columns(self):
        with self.assertRaises(ValueError):
            parse_dictionary('{"columns": []}', ["a"])

    def test_rejects_duplicate_columns(self):
        row = {"column": "a", "suggested_name": "a", "description": "Draft"}
        with self.assertRaises(ValueError):
            parse_dictionary(json.dumps({"columns": [row, row]}), ["a", "b"])

    def test_rejects_malformed_json(self):
        with self.assertRaises(ValueError):
            parse_dictionary("not JSON", ["a"])

if __name__ == "__main__":
    unittest.main()
