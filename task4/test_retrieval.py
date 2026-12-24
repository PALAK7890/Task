import unittest

from .retrieval import chunks, retrieve


class RetrievalTests(unittest.TestCase):
    def test_chunk_boundaries(self):
        records = list(chunks())
        self.assertEqual(len(dict(records)), 6)
        for source, body in records:
            self.assertIn(".md#", source)
            self.assertNotIn("##", body)
