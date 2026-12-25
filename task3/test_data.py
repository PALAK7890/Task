from unittest import TestCase

import pandas as pd

from .data import prepare_data


class DataTests(TestCase):
    def setUp(self):
        self.data = pd.DataFrame(
            {
                "UDI": [1, 2],
                "Type": ["M", "L"],
                "Air temperature [K]": [298.1, 298.2],
                "Process temperature [K]": [308.6, 308.7],
                "Rotational speed [rpm]": [1551, 1408],
                "Torque [Nm]": [42.8, 46.3],
                "Tool wear [min]": [0, 3],
                "Machine failure": [0, 1],
                "TWF": [0, 1],
            }
        )

    def test_excludes_ids_and_failure_flags(self):
        readings, failures = prepare_data(self.data)
        self.assertEqual(
            list(readings), ["grade", "air", "process", "rpm", "torque", "wear"]
        )
        self.assertEqual(failures.tolist(), [0, 1])

    def test_missing_torque(self):
        self.data.loc[0, "Torque [Nm]"] = None
        with self.assertRaisesRegex(ValueError, "Missing sensor"):
            prepare_data(self.data)

    def test_invalid_failure_label(self):
        self.data.loc[1, "Machine failure"] = 2
        with self.assertRaisesRegex(ValueError, "Machine failure"):
            prepare_data(self.data)
