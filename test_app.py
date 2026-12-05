import os
import unittest
from unittest.mock import patch

from streamlit.testing.v1 import AppTest


class TestLocalProfiling(unittest.TestCase):
    def test_example_without_api_key(self):
        with patch.dict(os.environ, {"OPENROUTER_API_KEY": ""}):
            app = AppTest.from_file("app.py").run()
            self.assertFalse(app.exception)
            app.checkbox[0].check().run()
            self.assertFalse(app.exception)
            profiles = app.dataframe[1].value.set_index("column")
            self.assertEqual(int(profiles.loc["amt", "null_count"]), 1)
            self.assertEqual(int(profiles.loc["cust_id", "distinct_non_null"]), 3)
            self.assertEqual(int(profiles.loc["order_dt", "row_count"]), 4)
            self.assertTrue(app.button[0].disabled)


if __name__ == "__main__":
    unittest.main()
