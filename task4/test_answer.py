from unittest import TestCase
from unittest.mock import patch

from .answer import answer, UNKNOWN


class AnswerTests(TestCase):
    hits = [{"text": "Record the reading.", "source": "test.md#Reading"}]

    @patch("task4.answer.generate")
    def test_no_context(self, generate):
        self.assertEqual(answer("why?", [], None)["answer"], UNKNOWN)
        generate.assert_not_called()
