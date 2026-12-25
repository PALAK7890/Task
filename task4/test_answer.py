from unittest import TestCase
from unittest.mock import patch

from .answer import UNKNOWN, answer


class AnswerTests(TestCase):
    def setUp(self):
        self.hits = [{"text": "Record the reading.", "source": "test.md#Reading"}]

    @patch("task4.answer.generate")
    def test_no_context(self, generate):
        self.assertEqual(answer("why?", [], None)["answer"], UNKNOWN)
        generate.assert_not_called()

    @patch("task4.answer.generate")
    def test_reject(self, generate):
        for value in ["UNKNOWN", "Record", "Record the reading. Restart."]:
            generate.return_value = value
            self.assertEqual(
                answer("what?", self.hits, None), {"answer": UNKNOWN, "citation": None}
            )

    @patch("task4.answer.generate", return_value="Second.")
    def test_citation(self, generate):
        hits = self.hits + [{"text": "Second.", "source": "second.md#Two"}]
        self.assertEqual(answer("what?", hits, None)["citation"], "second.md#Two")
