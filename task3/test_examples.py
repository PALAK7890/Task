from unittest import TestCase
from unittest.mock import Mock, patch

import numpy as np
import pandas as pd

from .examples import examples


class ExampleTests(TestCase):
    @patch("task3.examples.split_data")
    @patch("task3.examples.models")
    def test_selects_first_held_out_row_of_each_class(self, models, split_data):
        train = pd.DataFrame({"rpm": [800, 1200]})
        test = pd.DataFrame({"rpm": [900, 950, 1300]}, index=[9, 3, 7])
        labels = pd.Series([1, 0, 1], index=test.index)
        split_data.return_value = train, test, pd.Series([0, 1]), labels
        model = Mock()
        model.predict_proba.return_value = np.array([[0.51, 0.49], [0.5, 0.5]])
        models.return_value = [("demo", model)]

        cases = examples()
        self.assertEqual([case["input"]["rpm"] for case in cases], [950, 900])
        self.assertEqual([case["actual_failure"] for case in cases], [0, 1])
        self.assertIs(model.fit.call_args.args[0], train)
        self.assertFalse(cases[0]["predictions"]["demo"]["alert"])
        self.assertTrue(cases[1]["predictions"]["demo"]["alert"])
