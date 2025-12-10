import os
import unittest

from src.io_utils import load_transactions_from_csv, build_graph_from_transactions
from src.visualization import draw_global_graph, draw_ego_graph_for_item


class TestVisualization(unittest.TestCase):
    """
    可视化功能测试：
    1. 是否能正常生成全局关系图 market_graph.png
    2. 是否能正常生成某商品的 ego-network 图 ego_test.png
    3. 文件存在 & 文件大小非0（无内容失败）
    """

    @classmethod
    def setUpClass(cls):
        base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        cls.csv_path = os.path.join(base, "data", "Supermarket_dataset_PAI.csv")
        cls.out1 = os.path.join(base, "market_graph_test.png")
        cls.out2 = os.path.join(base, "ego_test.png")

        transactions = load_transactions_from_csv(cls.csv_path)
        cls.graph = build_graph_from_transactions(transactions)

    def test_generate_global_graph(self):
        """测试生成全局图"""
        draw_global_graph(self.graph, top_edges=50, outfile=self.out1)

        self.assertTrue(os.path.exists(self.out1), "未生成全局PNG图")
        self.assertGreater(os.path.getsize(self.out1), 1000, "PNG文件过小疑似生成失败")

    def test_generate_ego_graph(self):
        """测试生成ego子图"""
        draw_ego_graph_for_item(self.graph, "whole milk", top_k=20, outfile=self.out2)

        self.assertTrue(os.path.exists(self.out2), "未生成Ego图PNG")
        self.assertGreater(os.path.getsize(self.out2), 1000, "Ego图PNG文件太小")

    @classmethod
    def tearDownClass(cls):
        """测试完成后清理临时图文件"""
        for f in [cls.out1, cls.out2]:
            if os.path.exists(f):
                os.remove(f)


if __name__ == "__main__":
    unittest.main()
