import os
import unittest

from src.io_utils import load_transactions_from_csv, build_graph_from_transactions
from src.graph import MarketBasketGraph


class TestIntegrationPipeline(unittest.TestCase):
    """
    集成测试：从 CSV 文件到图结构，再到算法调用的一整条流水线。

    测试目标：
        1. 能正确从 data/Supermarket_dataset_PAI.csv 读取交易
        2. 能构建非空的 MarketBasketGraph
        3. 对常见商品（例如 whole milk）能够给出推荐结果
        4. BFS 搜索和全局频繁商品对挖掘能够运行并返回合理结果
    """

    @classmethod
    def setUpClass(cls) -> None:
        """
        在所有测试开始前运行一次：加载数据 & 构建图。
        这样避免对大 CSV 反复读取，节省时间。
        """
        # 计算 CSV 文件路径：项目根目录 / data / Supermarket_dataset_PAI.csv
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        csv_path = os.path.join(base_dir, "data", "Supermarket_dataset_PAI.csv")

        if not os.path.exists(csv_path):
            raise FileNotFoundError(
                f"未找到 CSV 文件：{csv_path}，请确认 data 目录和文件名是否正确。"
            )

        # 1. 加载交易
        cls.transactions = load_transactions_from_csv(csv_path)

        # 2. 根据交易构建图
        cls.graph: MarketBasketGraph = build_graph_from_transactions(cls.transactions)

    def test_transactions_not_empty(self):
        """数据集读取后，交易字典应该不是空的。"""
        self.assertGreater(len(self.transactions), 0, "交易数应大于 0")

    def test_graph_not_empty(self):
        """构建出的图中应该包含若干节点（商品）。"""
        self.assertGreater(len(self.graph.graph), 0, "图中商品节点数应大于 0")

    def test_common_item_has_neighbors(self):
        """
        图中一个常见商品（例如 whole milk）应该存在并有邻居。
        如果该商品不在图中，该测试会被标记为失败。
        """
        item = "whole milk"
        neighbors = self.graph.get_neighbors(item)

        # 至少应该有一些共购商品
        self.assertGreater(
            len(neighbors),
            0,
            msg=f"商品 '{item}' 应该在真实数据集中有共购邻居，但没有找到。",
        )

    def test_recommendation_pipeline(self):
        """
        对一个常见商品调用 recommend 函数，应该返回非空推荐结果。
        不强制检查具体内容，只确认流程正常。
        """
        item = "whole milk"
        rec = self.graph.recommend(item, k=5)

        # 推荐结果列表不应为空
        self.assertIsInstance(rec, list)
        self.assertGreater(len(rec), 0, "推荐结果不应为空")
        # 推荐结果中不应该包含起始商品本身
        self.assertNotIn(item, rec, "推荐结果中不应包含原商品本身")

    def test_bfs_related_items_pipeline(self):
        """
        调用 BFS 搜索相关商品，应该返回非空结果，
        并且所有返回的深度都大于等于 1。
        """
        item = "whole milk"
        related = self.graph.bfs_related_items(item, max_depth=2)

        self.assertIsInstance(related, dict)
        self.assertGreater(len(related), 0, "BFS 相关商品结果不应为空")

        for other_item, depth in related.items():
            self.assertGreaterEqual(
                depth, 1, f"商品 {other_item} 的 BFS 深度应至少为 1"
            )

    def test_global_top_pairs_pipeline(self):
        """
        调用全局频繁商品对挖掘函数，应返回若干对商品及其计数。
        不检查具体内容，只检查结构和非空性。
        """
        top_pairs = self.graph.get_global_top_pairs(k=10)

        self.assertIsInstance(top_pairs, list)
        self.assertGreater(len(top_pairs), 0, "全局频繁商品对结果不应为空")

        # 检查元素结构：((item_a, item_b), count)
        pair, count = top_pairs[0]
        self.assertIsInstance(pair, tuple)
        self.assertEqual(len(pair), 2)
        self.assertIsInstance(count, int)
        self.assertGreater(count, 0, "共购次数应大于 0")


if __name__ == "__main__":
    unittest.main()
