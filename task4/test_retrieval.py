from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase

from .retrieval import chunks, retrieve


class RetrievalTests(TestCase):
    def test_each_procedure_has_a_unique_source(self):
        sources = [source for source, _ in chunks()]
        self.assertEqual(len(sources), 6)
        self.assertEqual(len(set(sources)), len(sources))

    def test_subheading_stays_with_its_procedure(self):
        body = "Record the reading.\n### Follow-up\nReport unusual vibration."
        with TemporaryDirectory() as directory:
            folder = Path(directory)
            (folder / "pump.md").write_text(
                f"# Handbook\n## Vibration\n{body}\n## Leaks\nContact support.",
                encoding="utf-8",
            )
            hits = retrieve("unusual vibration", folder)

        self.assertEqual(hits[0]["source"], "pump.md#Vibration")
        self.assertEqual(hits[0]["text"], body)

    def test_empty_handbook(self):
        with TemporaryDirectory() as directory:
            self.assertEqual(retrieve("pump", Path(directory)), [])

    def test_best_match_for_each_procedure(self):
        cases = {
            "pump vibration reading": "pump.md#Pump vibration",
            "pump seal leak": "pump.md#Pump seal leak",
            "motor temperature alarm": "motor.md#Motor overheating",
            "grinding bearing": "motor.md#Motor bearing noise",
            "sensor calibration log": "sensors.md#Sensor drift",
            "missing channel data": "sensors.md#Missing sensor data",
        }
        for question, source in cases.items():
            with self.subTest(question=question):
                hits = retrieve(question)
                self.assertEqual(hits[0]["source"], source)

    def test_no_match(self):
        for question in ["", "the", "cafeteria menu"]:
            with self.subTest(question=question):
                self.assertEqual(retrieve(question), [])
