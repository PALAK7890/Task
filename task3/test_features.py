import unittest
from math import pi

import pandas as pd

from .features import engineer


class FeatureTests(unittest.TestCase):
    def test_units(self):
        row = engineer(
            pd.DataFrame(
                [{"air": 300, "process": 312, "rpm": 60, "torque": 2, "wear": 7}]
            )
        ).iloc[0]
        self.assertAlmostEqual(row.watts, 4 * pi)
        self.assertEqual(row.delta_k, 12)
        self.assertEqual(row.wear_load, 14)
