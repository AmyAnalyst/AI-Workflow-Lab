import unittest
from unittest.mock import Mock

from demo import exact, lookup, quote
from workflow import Source, run


class Pipeline(unittest.TestCase):
    def test_source(self):
        result = run("改期", lookup, quote, exact)
        self.assertEqual((result.status, result.source), ("草稿就绪", "预约指南"))

    def test_missing(self):
        build = Mock()
        for source in (None, Source("", "示例"), Source("手册", " ")):
            self.assertEqual(
                run("开票", lambda _: source, build, exact).status, "转人工"
            )
        build.assert_not_called()

    def test_stop(self):
        result = run("改期", lookup, lambda *_: "改期免费", exact)
        self.assertEqual(result.status, "待复核")
        self.assertFalse(result.draft)

    def test_empty(self):
        with self.assertRaises(ValueError):
            run(" ", lookup, quote, exact)
