# tests/test_analysis_output.py

import unittest
from io import StringIO
from unittest.mock import patch

from src.graph import MarketBasketGraph
from src.analysis import (
    print_item_neighbors,
    print_recommendations,
    print_bfs_related_items,
    print_global_top_pairs,
)


class TestAnalysisOutput(unittest.TestCase):
    """
    测试 analysis.py 中的打印函数是否输出了关键内容。

    使用一个小型手工构造的数据集，便于验证：
        交易1: ["milk", "bread", "butter"]
        交易2: ["milk", "bread"]
        交易3: ["bread", "eggs"]
    """

    def setUp(self) -> None:
        self.graph = MarketBasketGraph()
        self.graph.add_transaction(["milk", "bread", "butter"])
        self.graph.add_transaction(["milk", "bread"])
        self.graph.add_transaction(["bread", "eggs"])

    def test_print_item_neighbors(self):
        """打印邻居时，输出应包含相关商品名称。"""
        with patch("sys.stdout", new=StringIO()) as fake_out:
            print_item_neighbors(self.graph, "milk", limit=10)
            output = fake_out.getvalue()

        self.assertIn("bread", output)
        self.assertIn("butter", output)
        self.assertIn("与 'milk' 存在共购关系", output)

    def test_print_recommendations(self):
        """打印推荐结果时，应包含 Top-K 推荐商品名。"""
        with patch("sys.stdout", new=StringIO()) as fake_out:
            print_recommendations(self.graph, "milk", k=2)
            output = fake_out.getvalue()

        # milk 和 bread 的共购次数最高，bread 应在推荐中出现
        self.assertIn("bread", output)
        self.assertIn("推荐结果（仅商品名）", output)

    def test_print_bfs_related_items(self):
        """
        BFS 相关商品输出：
          从 milk 出发，在两步内可以到 bread, butter, eggs
        """
        with patch("sys.stdout", new=StringIO()) as fake_out:
            print_bfs_related_items(self.graph, "milk", max_depth=2, limit=10)
            output = fake_out.getvalue()

        self.assertIn("bread", output)
        self.assertIn("butter", output)
        self.assertIn("eggs", output)
        self.assertIn("BFS 从 'milk' 出发", output)

    def test_print_global_top_pairs(self):
        """全局最高频商品对输出应包含 (bread, milk)。"""
        with patch("sys.stdout", new=StringIO()) as fake_out:
            print_global_top_pairs(self.graph, k=3)
            output = fake_out.getvalue()

        # 由于边按字典序存储，(bread, milk) 是标准形式
        self.assertIn("(bread, milk)", output)
        self.assertIn("[全局前 3 高频商品对]", output)


if __name__ == "__main__":
    unittest.main()
