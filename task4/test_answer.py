from unittest import TestCase
from unittest.mock import patch

from .answer import UNKNOWN, answer


class AnswerTests(TestCase):
    @patch("task4.answer.generate")
    def test_no_matches_skips_the_model(self, generate):
        result = answer("What is the speed limit?", [], None)
        self.assertEqual(result, {"answer": UNKNOWN, "citation": None})
        generate.assert_not_called()

    @patch("task4.answer.generate")
    def test_rejects_incomplete_or_invented_instructions(self, generate):
        hits = [{"text": "Record the reading.", "source": "pump.md#Vibration"}]
        for text in ["UNKNOWN", "Record", "Record the reading. Restart."]:
            with self.subTest(text=text):
                generate.return_value = text
                result = answer("What should I record?", hits, None)
                self.assertEqual(result, {"answer": UNKNOWN, "citation": None})

    def test_cites_the_selected_passage_even_when_it_ranks_second(self):
        hits = [
            {"text": "Log the speed.", "source": "motor.md#Noise"},
            {"text": "Log the temperature.", "source": "motor.md#Overheating"},
        ]
        with patch("task4.answer.generate", return_value="Log the temperature."):
            result = answer("What should I log for overheating?", hits, None)

        self.assertEqual(result["answer"], "Log the temperature.")
        self.assertEqual(result["citation"], "motor.md#Overheating")
