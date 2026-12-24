import unittest

from .retrieval import chunks, retrieve


class RetrievalTests(unittest.TestCase):
    def test_chunk_boundaries(self):
        records = list(chunks())
        self.assertEqual(len(dict(records)), 6)
        for source, body in records:
            self.assertIn(".md#", source)
            self.assertNotIn("##", body)

    def test_ranking(self):
        cases = {
            "pump vibration reading": "Pump vibration",
            "pump seal leak": "Pump seal leak",
            "motor temperature alarm": "Motor overheating",
            "grinding bearing": "Motor bearing noise",
            "sensor calibration log": "Sensor drift",
            "missing channel data": "Missing sensor data",
        }
        for question, title in cases.items():
            with self.subTest(question=question):
                self.assertTrue(retrieve(question)[0]["source"].endswith("#" + title))

    def test_no_match(self):
        for question in ["", "the", "cafeteria menu"]:
            self.assertEqual(retrieve(question), [])
