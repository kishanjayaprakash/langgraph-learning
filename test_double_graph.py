import unittest

from double_graph import graph


class TestDoublingGraph(unittest.TestCase):
    def test_trace(self):
        updates = list(graph.stream({"number": 1}, stream_mode="updates"))
        expected = [{"double": {"number": n}} for n in (2, 4, 8, 16, 32, 64, 128)]
        self.assertEqual(updates, expected + [{"finish": {"number": 128}}])

    def test_threshold(self):
        for start, result in [(49, 196), (50, 100), (100, 200)]:
            with self.subTest(start=start):
                self.assertEqual(graph.invoke({"number": start}), {"number": result})

    def test_invalid_start(self):
        for start in (0, -1, True, 1.5):
            with self.subTest(start=start), self.assertRaises(ValueError):
                graph.invoke({"number": start})
