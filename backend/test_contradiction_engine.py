"""
ThinkCheck Lite 矛盾检测引擎测试用例
使用 Python unittest 模块编写
"""

import unittest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from contradiction_engine import ContradictionEngine


class TestContradictionEngine(unittest.TestCase):
    """矛盾检测引擎测试类"""

    def setUp(self):
        """每个测试前初始化引擎"""
        self.engine = ContradictionEngine()

    def test_normal_text_no_contradiction(self):
        """测试正常文本（无矛盾）返回空列表"""
        text = "今天天气很好，我打算去公园散步。公园里有很多花草树木，空气清新宜人。"
        result = self.engine.analyze(text)
        self.assertEqual(len(result), 0)

    def test_antonym_contradiction(self):
        """测试反义词矛盾（同时包含\"是\"和\"不是\"的文本）"""
        text = "这个产品是好的。但是，这个产品不是好的。"
        result = self.engine.analyze(text)
        self.assertGreater(len(result), 0)
        antonym_results = [r for r in result if r.type == "antonym"]
        self.assertGreater(len(antonym_results), 0)

    def test_numeric_conflict(self):
        """测试数字冲突（同一实体有不同数字）"""
        text = "这个项目的成本是100元。实际上，这个项目的成本是200元。"
        result = self.engine.analyze(text)
        self.assertGreater(len(result), 0)
        numeric_results = [r for r in result if r.type == "numeric"]
        self.assertGreater(len(numeric_results), 0)

    def test_temporal_order_contradiction(self):
        """测试时间顺序矛盾（\"首先\"出现在\"最后\"之后）"""
        text = "最后，我们需要完成准备工作。首先，开始执行主要任务。"
        result = self.engine.analyze(text)
        self.assertGreater(len(result), 0)
        temporal_results = [r for r in result if r.type == "temporal"]
        self.assertGreater(len(temporal_results), 0)

    def test_empty_and_short_text(self):
        """测试空文本和过短文本的边界情况"""
        # 空文本
        result_empty = self.engine.analyze("")
        self.assertEqual(len(result_empty), 0)

        # 过短文本（小于最小句子长度）
        result_short = self.engine.analyze("你好")
        self.assertEqual(len(result_short), 0)

        # 刚好达到最小长度的文本（无矛盾）
        result_min = self.engine.analyze("今天很好")
        self.assertEqual(len(result_min), 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)