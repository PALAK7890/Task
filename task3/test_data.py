from unittest import TestCase
from unittest.mock import patch

import pandas as pd

from .data import COLUMNS, load


class DataTests(TestCase):
    @patch("task3.data.CSV")
    @patch("task3.data.pd.read_csv")
    def test_allowlist(self, read, cache):
        frame = pd.DataFrame({key: [1, 2] for key in COLUMNS})
        frame["Machine failure"] = [1, 0]
        frame["TWF"] = frame["UDI"] = [1, 0]
        read.return_value = frame
        features, labels = load()
        self.assertEqual(
            list(features), ["grade", "air", "process", "rpm", "torque", "wear"]
        )
        self.assertEqual(labels.tolist(), [1, 0])

    @patch("task3.data.CSV")
    @patch("task3.data.pd.read_csv")
    def test_missing(self, read, cache):
        frame = pd.DataFrame({key: [None, 2] for key in COLUMNS})
        frame["Machine failure"] = [1, 0]
        read.return_value = frame
        with self.assertRaises(ValueError):
            load()
