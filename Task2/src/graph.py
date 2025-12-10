from collections import deque
from typing import Dict, List, Tuple


class MarketBasketGraph:
    """
    使用无向加权图（Undirected Weighted Graph）表示超市商品共购网络。

    设计说明：
    - 每个节点：一种商品（字符串，item name）
    - 每条边：两种商品在同一笔交易中共同出现过
    - 边的权重：共购次数（出现次数越高，权重越大）

    内部存储结构为邻接表（Adjacency List）：
        self.graph[item][other_item] = count

    示例：
        {
            "whole milk": {
                "other vegetables": 222,
                "rolls/buns": 209,
                ...
            },
            "rolls/buns": {
                "whole milk": 209,
                ...
            }
        }
    """

    def __init__(self) -> None:
        # 邻接表：{ item: { other_item: count, ... }, ... }
        self.graph: Dict[str, Dict[str, int]] = {}

    # ========= 基础图构建部分 =========

    def add_cooccurrence(self, item_a: str, item_b: str) -> None:
        """
        记录商品 item_a 和 item_b 在同一笔交易中共同出现一次。
        由于是无向图，需要同时更新 a->b 和 b->a 两个方向的计数。
        """
        if item_a not in self.graph:
            self.graph[item_a] = {}
        if item_b not in self.graph:
            self.graph[item_b] = {}

        # A -> B 权重 +1
        self.graph[item_a][item_b] = self.graph[item_a].get(item_b, 0) + 1
        # B -> A 权重 +1（无向图对称）
        self.graph[item_b][item_a] = self.graph[item_b].get(item_a, 0) + 1

    def add_transaction(self, items: List[str]) -> None:
        """
        输入一笔交易（一个商品列表），对其中所有商品对的共购次数 +1。

        例如 items = ["whole milk", "yogurt", "rolls/buns"]
        会更新：
            (whole milk, yogurt)
            (whole milk, rolls/buns)
            (yogurt, rolls/buns)
        """
        n = len(items)
        for i in range(n):
            for j in range(i + 1, n):
                a = items[i]
                b = items[j]
                if a != b:
                    self.add_cooccurrence(a, b)

    def get_neighbors(self, item: str) -> Dict[str, int]:
        """
        查询与某个商品存在共购关系的所有邻居商品及共购次数。
        返回一个字典：{ other_item: count, ... }。
        如果该商品从未出现过，返回空字典。
        """
        return self.graph.get(item, {})

    # ========= 排序 & 推荐（Sorting and ranking） =========

    def _selection_sort_pairs(
        self, pairs: List[Tuple[str, int]]
    ) -> List[Tuple[str, int]]:
        """
        对 (key, count) 形式的列表按 count 从大到小排序。
        使用“选择排序”(Selection Sort)，时间复杂度 O(n^2)，
        符合课堂讲解的基础排序算法要求。

        输入示例:
            [("bread", 10), ("milk", 5), ...]
        输出示例(降序):
            [("bread", 10), ("milk", 5), ...]
        """
        arr = pairs[:]  # 拷贝，避免修改原列表
        n = len(arr)

        for i in range(n - 1):
            max_index = i
            for j in range(i + 1, n):
                # 比较的是第二个元素：次数 count
                if arr[j][1] > arr[max_index][1]:
                    max_index = j
            if max_index != i:
                arr[i], arr[max_index] = arr[max_index], arr[i]

        return arr

    def get_top_cooccurring_items(
        self, item: str, k: int = 5
    ) -> List[Tuple[str, int]]:
        """
        返回与某个商品共购次数最高的前 k 个商品及其次数。

        返回形式：
            [("other vegetables", 222), ("rolls/buns", 209), ...]
        """
        neighbors = self.get_neighbors(item)  # {商品: 次数}
        if not neighbors:
            return []

        pairs = list(neighbors.items())
        sorted_pairs = self._selection_sort_pairs(pairs)
        return sorted_pairs[:k]

    def recommend(self, item: str, k: int = 3) -> List[str]:
        """
        基于共购频率的简单推荐函数：
        输入一个商品名，输出与其最常一起被购买的前 k 个商品名列表。

        例如：
            recommend("whole milk", 3)
            -> ["other vegetables", "rolls/buns", "soda"]
        """
        top_pairs = self.get_top_cooccurring_items(item, k)
        return [name for (name, _count) in top_pairs]

    # ========= 图遍历 / 搜索（Graph traversal: BFS） =========

    def bfs_related_items(self, start_item: str, max_depth: int = 2) -> Dict[str, int]:
        """
        从起始商品 start_item 开始进行广度优先搜索（BFS），
        找出在最多 max_depth 步之内可以到达的相关商品。

        返回一个字典 { item: depth }：
            depth = 1 表示直接共购；
            depth = 2 表示“共购的共购”，以此类推。

        这部分展示了在图结构上的遍历/搜索算法 (Graph traversal)，
        满足作业中 BFS/DFS 的算法要求。
        """
        if start_item not in self.graph:
            return {}

        visited: Dict[str, int] = {start_item: 0}
        q: deque[str] = deque([start_item])

        while q:
            current = q.popleft()
            current_depth = visited[current]

            if current_depth >= max_depth:
                # 达到最大深度，不再向更深层扩展
                continue

            for neighbor in self.graph[current]:
                if neighbor not in visited:
                    visited[neighbor] = current_depth + 1
                    q.append(neighbor)

        # 不返回起点本身，只返回相关商品
        visited.pop(start_item, None)
        return visited

    # ========= 频繁商品对挖掘（Frequent pair mining） =========

    def get_global_top_pairs(self, k: int = 10) -> List[Tuple[Tuple[str, str], int]]:
        """
        在整个图中挖掘共购次数最高的前 k 个商品对。
        这是一个简单的“频繁商品对挖掘”(frequent pair mining) 实现。

        返回列表：
            [((item_a, item_b), count), ...]
        其中 (item_a, item_b) 为商品对，count 为共购次数。
        """
        pairs: List[Tuple[Tuple[str, str], int]] = []

        # 为避免重复统计 (a, b) 和 (b, a)，规定只保留 item_a < item_b 的一份
        for item_a, neighbors in self.graph.items():
            for item_b, count in neighbors.items():
                if item_a < item_b:
                    pairs.append(((item_a, item_b), count))

        # 利用前面实现的选择排序算法，对商品对按 count 降序排序
        sorted_pairs = self._selection_sort_pairs(pairs)
        return sorted_pairs[:k]

    # ========= 打印辅助 =========

    def __str__(self) -> str:
        """
        打印图结构的前几行，方便调试和观察。
        """
        if not self.graph:
            return "(图为空)"

        lines: List[str] = []
        for i, (item, neighbors) in enumerate(self.graph.items()):
            lines.append(f"{item} -> {neighbors}")
            if i >= 4:  # 只显示前5行
                lines.append("...(更多节点省略)")
                break
        return "\n".join(lines)
