# tests/test_full_integration.py

import unittest
import os

from src.io_utils import load_transactions_from_csv, build_graph_from_transactions
from src.graph import MarketBasketGraph


class TestFullIntegration(unittest.TestCase):
    """
    使用真实数据文件，测试从 CSV -> 交易列表 -> 图 -> 分析结果 的完整流程。
    """

    @classmethod
    def setUpClass(cls) -> None:
        # 项目根目录: tests/ 的上一层
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        csv_path = os.path.join(base_dir, "data", "Supermarket_dataset_PAI.csv")

        if not os.path.exists(csv_path):
            # 如果没有数据文件，整组测试跳过
            raise unittest.SkipTest(f"数据文件不存在: {csv_path}")

        cls.csv_path = csv_path
        cls.transactions = load_transactions_from_csv(csv_path)
        cls.graph: MarketBasketGraph = build_graph_from_transactions(cls.transactions)

    def test_transaction_and_item_counts_sanity(self):
        """基本 sanity check：交易数量和商品种类数量是否在合理范围内。"""
        # 你之前运行 main.py 的结果是：14963 笔交易，167 种商品
        self.assertGreaterEqual(len(self.transactions), 1000)
        self.assertGreaterEqual(len(self.graph.graph), 50)

    def test_rolls_buns_top_neighbors(self):
        """
        对应业务问题1：
          Which items are most frequently bought together with bread?
        在数据集中，'rolls/buns' 是主力面包类商品之一。
        """
        top_with_buns = self.graph.get_top_cooccurring_items("rolls/buns", k=5)
        # 把 (item, count) 拆成名称列表
        top_names = [name for name, _ in top_with_buns]

        # 根据你之前的运行结果，前几名应该是：
        # whole milk, other vegetables, soda, yogurt, tropical fruit
        expected_prefix = [
            "whole milk",
            "other vegetables",
            "soda",
            "yogurt",
            "tropical fruit",
        ]

        # 只比较前 5 项的名字是否与我们观察到的一致
        self.assertEqual(top_names, expected_prefix)

    def test_global_top3_pairs(self):
        """
        对应业务问题2：
          所有交易中最常见的三大产品组合是什么？
        根据之前 main.py 的输出，Top3 应该是：
          (other vegetables, whole milk) : 222
          (rolls/buns, whole milk)       : 209
          (soda, whole milk)             : 174
        """
        top3 = self.graph.get_global_top_pairs(k=3)
        pairs_only = [p for (p, _) in top3]

        expected_pairs = [
            ("other vegetables", "whole milk"),
            ("rolls/buns", "whole milk"),
            ("soda", "whole milk"),
        ]

        self.assertEqual(pairs_only, expected_pairs)

    def test_example_pair_whole_milk_and_rolls_buns(self):
        """
        对应业务问题3：
          如何快速判断两件商品是否经常共购？
          以 ('whole milk', 'rolls/buns') 为示例对。
        我们检查：
          - 这条边在图中存在
          - 共购次数足够大（>= 200）
        """
        neighbors = self.graph.get_neighbors("whole milk")
        self.assertIn("rolls/buns", neighbors)

        count = neighbors["rolls/buns"]
        # 之前运行 main.py 的结果是 209，这里给一个下界，防止未来数据有微调
        self.assertGreaterEqual(count, 200)


if __name__ == "__main__":
    unittest.main()
