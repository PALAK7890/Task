from math import pi
from unittest import TestCase

import pandas as pd

from .features import engineer


class FeatureTests(TestCase):
    def test_power_at_one_revolution_per_second(self):
        reading = {"air": 300, "process": 312, "rpm": 60, "torque": 2, "wear": 7}
        row = engineer(pd.DataFrame([reading])).iloc[0]

        self.assertAlmostEqual(row.watts, 4 * pi)
        self.assertAlmostEqual(row.power_squared, (4 * pi / 1000) ** 2)
        self.assertEqual(row.delta_k, 12)
        self.assertEqual(row.wear_load, 14)
