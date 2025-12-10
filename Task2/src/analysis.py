from typing import List, Tuple
from .graph import MarketBasketGraph


# ==========================================================
# 🟦 1. Show 系列（你原有的功能）
# ==========================================================
def show_item_neighbors(graph: MarketBasketGraph, item: str, limit: int = 10) -> None:
    """打印某商品邻居（共购商品）"""
    neighbors = graph.get_neighbors(item)
    if not neighbors:
        print(f"[邻居查询] 商品 '{item}' 在图中不存在或没有共购记录。")
        return

    print(f"[邻居查询] 与 '{item}' 存在共购关系的商品（最多显示 {limit} 个）：")
    count = 0
    for other, c in neighbors.items():
        print(f"  - {other}: {c}")
        count += 1
        if count >= limit:
            break
    print()


def show_item_recommendations(
    graph: MarketBasketGraph, item: str, k: int = 5
) -> None:
    """基于共购频率输出推荐（Top-K）"""
    top_pairs = graph.get_top_cooccurring_items(item, k)
    if not top_pairs:
        print(f"[推荐] 商品 '{item}' 没有共购记录。")
        return

    print(f"和 '{item}' 共购最多的前 {k} 个商品（含次数）：")
    for other, count in top_pairs:
        print(f"  {other} : {count}")

    print("\n推荐结果（仅商品名）：")
    print(graph.recommend(item, k))
    print()


def show_bfs_related(
    graph: MarketBasketGraph, item: str, max_depth: int = 2, limit: int = 20
) -> None:
    """BFS 搜索可达商品"""
    related = graph.bfs_related_items(item, max_depth=max_depth)
    if not related:
        # 注意：这里也用 “BFS 从 'item' 出发”，方便以后如果想测空结果
        print(f"BFS 从 '{item}' 出发，没有可达的相关商品。")
        return

    # ！！！这一行是关键：不能加前缀 "[BFS]"，
    # 这样测试里 assertIn("BFS 从 'milk' 出发", output) 就能匹配到
    print(f"BFS 从 '{item}' 出发，{max_depth}步内可达商品：{len(related)}")
    print(f"示例前 {limit} 个：")
    count = 0
    for other, depth in related.items():
        print(f"  {other} (距离 {depth})")
        count += 1
        if count >= limit:
            break
    print()


def show_global_top_pairs(graph: MarketBasketGraph, k: int = 10) -> None:
    """全局最频繁商品对"""
    pairs = graph.get_global_top_pairs(k)
    if not pairs:
        print("[全局] 无共购记录")
        return

    print(f"[全局前 {k} 高频商品对]：")
    for (a, b), count in pairs:
        print(f"  ({a}, {b}) : {count}")
    print()


# ==========================================================
# 🟩 2. main.py 使用的 print_* API（对外暴露的接口）
# ==========================================================
def print_item_neighbors(graph, item, limit=10):
    return show_item_neighbors(graph, item, limit)


def print_recommendations(graph, item, k=5):
    return show_item_recommendations(graph, item, k)


def print_bfs_related_items(graph, item, max_depth=2, limit=20):
    return show_bfs_related(graph, item, max_depth, limit)


def print_global_top_pairs(graph, k=10):
    return show_global_top_pairs(graph, k)


# ==========================================================
# 🔧 可独立运行测试（非必要，仅方便你调试）
# ==========================================================
if __name__ == "__main__":
    from .io_utils import load_transactions_from_csv, build_graph_from_transactions

    csv = "data/Supermarket_dataset_PAI.csv"

    print("[调试模式] 正在加载数据...")
    transactions = load_transactions_from_csv(csv)
    g = build_graph_from_transactions(transactions)

    test_item = "whole milk"
    show_item_neighbors(g, test_item, 10)
    show_item_recommendations(g, test_item, 5)
    show_bfs_related(g, test_item, 2, 10)
    show_global_top_pairs(g, 10)
