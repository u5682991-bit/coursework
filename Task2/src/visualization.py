import matplotlib.pyplot as plt
import networkx as nx
from typing import Dict, Tuple
from .graph import MarketBasketGraph


def draw_global_graph(
    graph: MarketBasketGraph, top_edges: int = 80, outfile: str = "market_graph.png"
) -> None:
    """
    绘制全局共购图，只展示权重最高的 top_edges 条边。
    """
    G = nx.Graph()

    # ---- 1. 收集边并排序（选择排序/或用 sorted 更方便）----
    edges = []
    for item, neighbors in graph.graph.items():
        for other, weight in neighbors.items():
            if item < other:  # 避免重复加入无向边
                edges.append((item, other, weight))

    edges = sorted(edges, key=lambda x: x[2], reverse=True)[:top_edges]

    # 若无边可画，直接返回
    if not edges:
        print(f"[可视化] 图中无边，跳过绘图。")
        return

    # ---- 2. 添加节点与权重边 ----
    for item, other, weight in edges:
        G.add_edge(item, other, weight=weight)

    # ---- 3. 布局与绘制 ----
    plt.figure(figsize=(14, 10))
    pos = nx.spring_layout(G, seed=42, k=0.35)

    nx.draw_networkx_nodes(G, pos, node_size=300, node_color="skyblue")
    nx.draw_networkx_edges(
        G, pos,
        width=[w / max(e[2] for e in edges) * 4 for *_, w in edges],
        alpha=0.8
    )
    nx.draw_networkx_labels(G, pos, font_size=8)

    plt.title(f"Market Basket Co-occurrence Graph (Top {top_edges} Edges)")
    plt.axis("off")
    plt.tight_layout()
    plt.savefig(outfile, dpi=300)
    plt.close()


def draw_ego_graph_for_item(
    graph: MarketBasketGraph, item: str, top_k: int = 20, outfile: str = None
) -> None:
    """
    绘制某商品为中心的 Ego Graph（局部图）。
    """
    neighbors_dict = graph.get_neighbors(item)
    if not neighbors_dict:
        print(f"[可视化] 商品 '{item}' 不存在或无邻居，跳过绘图。")
        return

    # 只截取前top_k个邻居
    neighbors_sorted = sorted(neighbors_dict.items(), key=lambda x: x[1], reverse=True)[:top_k]

    G = nx.Graph()
    G.add_node(item)

    for other, weight in neighbors_sorted:
        G.add_edge(item, other, weight=weight)

    if outfile is None:
        outfile = f"ego_{item.replace(' ', '_')}.png"

    plt.figure(figsize=(10, 8))
    pos = nx.spring_layout(G, seed=42, k=0.7)

    nx.draw_networkx_nodes(G, pos, node_size=350, node_color="orange")
    nx.draw_networkx_edges(
        G, pos,
        width=[w / max(weight for _, weight in neighbors_sorted) * 6 for _, w in neighbors_sorted]
    )
    nx.draw_networkx_labels(G, pos, font_size=9)

    plt.title(f"Ego Graph for '{item}' (top {top_k} neighbors)")
    plt.axis("off")
    plt.tight_layout()
    plt.savefig(outfile, dpi=300)
    plt.close()


if __name__ == "__main__":
    # 便利测试
    from .io_utils import load_transactions_from_csv, build_graph_from_transactions
    csv = "data/Supermarket_dataset_PAI.csv"
    transactions = load_transactions_from_csv(csv)
    g = build_graph_from_transactions(transactions)

    draw_global_graph(g, top_edges=50, outfile="test_global.png")
    draw_ego_graph_for_item(g, "whole milk", top_k=15, outfile="test_ego.png")
    print("绘图测试完成！")
