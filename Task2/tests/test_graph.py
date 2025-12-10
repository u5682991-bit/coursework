import unittest

from src.graph import MarketBasketGraph


class TestMarketBasketGraph(unittest.TestCase):
    """
    针对 MarketBasketGraph 类的单元测试。

    使用一个小型手工构造的数据集，便于验证：
        交易1: ["milk", "bread", "butter"]
        交易2: ["milk", "bread"]
        交易3: ["bread", "eggs"]

    由此可以推导出：
        milk - bread  : 2 次
        milk - butter : 1 次
        bread - butter: 1 次
        bread - eggs  : 1 次
    """

    def setUp(self) -> None:
        self.graph = MarketBasketGraph()
        # 构造三笔简单交易
        self.graph.add_transaction(["milk", "bread", "butter"])
        self.graph.add_transaction(["milk", "bread"])
        self.graph.add_transaction(["bread", "eggs"])

    def test_add_transaction_basic_edges(self):
        """测试 add_transaction 是否正确生成边和计数。"""
        # 检查 milk 的邻居
        neighbors_milk = self.graph.get_neighbors("milk")
        self.assertIn("bread", neighbors_milk)
        self.assertIn("butter", neighbors_milk)
        self.assertEqual(neighbors_milk["bread"], 2)
        self.assertEqual(neighbors_milk["butter"], 1)

        # 检查 bread 的邻居
        neighbors_bread = self.graph.get_neighbors("bread")
        # milk, butter, eggs 都应存在
        self.assertIn("milk", neighbors_bread)
        self.assertIn("butter", neighbors_bread)
        self.assertIn("eggs", neighbors_bread)
        self.assertEqual(neighbors_bread["milk"], 2)
        self.assertEqual(neighbors_bread["butter"], 1)
        self.assertEqual(neighbors_bread["eggs"], 1)

    def test_get_neighbors_empty(self):
        """查询不存在的商品时，应返回空字典。"""
        self.assertEqual(self.graph.get_neighbors("cheese"), {})

    def test_get_top_cooccurring_items(self):
        """
        测试 get_top_cooccurring_items 是否按共购次数降序返回正确结果。
        对于 milk，bread 的计数最高，应排在第一位。
        """
        top = self.graph.get_top_cooccurring_items("milk", k=5)
        # 至少应该有1个结果
        self.assertGreaterEqual(len(top), 1)
        # 第一个应该是 bread，计数为 2
        first_item, first_count = top[0]
        self.assertEqual(first_item, "bread")
        self.assertEqual(first_count, 2)

    def test_recommend(self):
        """
        测试 recommend 接口。
        对于 milk，Top1 推荐应为 bread。
        """
        rec = self.graph.recommend("milk", k=1)
        self.assertEqual(rec, ["bread"])

    def test_bfs_related_items(self):
        """
        测试 BFS 相关商品搜索。
        从 milk 出发，最大深度 2：
            depth 1: bread, butter
            depth 2: eggs (通过 bread 到达)
        """
        related = self.graph.bfs_related_items("milk", max_depth=2)

        # 应该包含 bread、butter、eggs
        self.assertIn("bread", related)
        self.assertIn("butter", related)
        self.assertIn("eggs", related)

        # 距离判断
        self.assertEqual(related["bread"], 1)
        self.assertEqual(related["butter"], 1)
        self.assertEqual(related["eggs"], 2)

    def test_get_global_top_pairs(self):
        """
        测试全局最频繁商品对挖掘。
        在当前小图中，(bread, milk) 的共购次数最高，为 2。
        """
        top_pairs = self.graph.get_global_top_pairs(k=3)
        self.assertGreaterEqual(len(top_pairs), 1)

        # top_pairs 元素形式： ((item_a, item_b), count)
        (item_a, item_b), count = top_pairs[0]

        # 由于在实现中约定 item_a < item_b（按字典序），
        # 在 "bread" 和 "milk" 中，"bread" < "milk"
        self.assertEqual((item_a, item_b), ("bread", "milk"))
        self.assertEqual(count, 2)

    def test_str_output_not_empty(self):
        """
        测试 __str__ 方法，确保打印图时不会返回空串，
        且包含我们插入的某个商品名称。
        """
        s = str(self.graph)
        self.assertTrue(len(s) > 0)
        self.assertIn("milk", s)


if __name__ == "__main__":
    unittest.main()
