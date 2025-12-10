import os
from collections import Counter

from src.io_utils import load_transactions_from_csv, build_graph_from_transactions
from src.analysis import (
    print_item_neighbors,
    print_recommendations,
    print_bfs_related_items,
    print_global_top_pairs,
)
from src.visualization import draw_global_graph, draw_ego_graph_for_item
from src.graph import MarketBasketGraph


# ======================== 任务功能模块 ========================

# Q1 浏览与 bread 相关的 Top-K 商品
def task_q1_items_with_bread(graph: MarketBasketGraph) -> None:
    default_item = "rolls/buns"
    user_item = input(
        f"请输入与bread常搭配的商品(如：milk、butter、jam等，回车默认 {default_item}): "
    ).strip() or default_item

    top_with_bread = graph.get_top_cooccurring_items(user_item, k=5)

    print(f"\n问题1：哪些物品最常和“{user_item}”一起买？")
    for item, cnt in top_with_bread:
        print(f"  - {item}（共购次数：{cnt}）")
    print()


# Q2 全局最频繁商品组合 Top-N
def task_q2_global_top_pairs(graph: MarketBasketGraph) -> None:
    raw_n = input("请输入 Top-N 组合数(显示最常见的N个商品对，默认3): ").strip()
    n = int(raw_n) if raw_n.isdigit() and int(raw_n) > 0 else 3

    top_pairs = graph.get_global_top_pairs(k=n)
    print("\n问题2：全局最常见的商品组合：")
    for (a, b), cnt in top_pairs:
        print(f"  ({a}, {b}) : {cnt}")
    print()


# Q3 判断商品对是否强关联（给出权重与排名）
def task_q3_pair_strong_cooccurrence(graph: MarketBasketGraph) -> None:
    a = input("请输入第一个商品(如：whole milk): ").strip()
    b = input("请输入第二个商品(如：other vegetables): ").strip()

    neighbors = graph.get_neighbors(a)
    if not neighbors:
        print(f"商品 {a} 没有共购记录\n")
        return

    count = neighbors.get(b, 0)
    rank = sorted(neighbors.items(), key=lambda x: x[1], reverse=True)
    rank = next((i+1 for i,(x,_) in enumerate(rank) if x==b), "未进入前列")

    print(f"\n问题3：'{a}' 与 '{b}' 共购次数 = {count}，排名 = {rank}")
    if count > 0:
        print("→ 属于强关联商品对。\n")
    else:
        print("→ 共购弱/无关联。\n")


# Q4 局部关系图
def task_q4_draw_ego_graph(graph, base_dir):
    item = input("输入商品名生成其局部关系图(Top 20邻近商品，如：whole milk): ").strip()
    filename = os.path.join(base_dir,f"ego_{item.replace(' ','_')}.png")
    draw_ego_graph_for_item(graph,item,top_k=20,outfile=filename)
    print(f"生成成功：{filename}\n")


# Q5 推荐商品
def task_q5_recommend(graph) -> None:
    item = input("输入商品名进行推荐(推荐与其常搭配的Top 10商品，如：whole milk): ").strip()
    print_recommendations(graph, item, k=10)
    print()


# Q6 BFS 扩展商品探索
def task_q6_bfs(graph) -> None:
    item = input("输入起点商品(如：whole milk): ").strip()
    depth = input("输入最大探索深度(1-3为佳，默认2): ").strip()
    depth = int(depth) if depth.isdigit() else 2
    print_bfs_related_items(graph, item, max_depth=depth, limit=20)
    print()


# Q7 计算中心性（网络最重要商品）
def task_q7_central(graph) -> None:
    k = input("输入Top-K(显示共购总权重最高的K个核心商品，默认10): ").strip()
    k = int(k) if k.isdigit() else 10

    # 计算每个商品的"强度"（即与其他商品的共购次数总和），强度高的商品是网络中心
    strength = [(item, sum(neighbors.values())) for item, neighbors in graph.graph.items()]
    strength.sort(key=lambda x: x[1], reverse=True)

    print("\n最核心商品：")
    for name, val in strength[:k]:
        print(f"  {name}：总权重 {val}")
    print()


# Q8 全局关系图
def task_q8_global_graph(graph, base_dir) -> None:
    top = input("输入Top-E(显示权重最高的E条边，默认80): ").strip()
    top = int(top) if top.isdigit() else 80
    filename = os.path.join(base_dir, "market_graph.png")
    draw_global_graph(graph, top_edges=top, outfile=filename)
    print(f"全局图已生成：{filename}\n")


# Q9 单品出现频率（热销商品榜）
def task_q9_frequency(transactions) -> None:
    n = input("输入Top-N(显示出现频率最高的N个商品，默认20): ").strip()
    n = int(n) if n.isdigit() else 20
    # 统计所有交易中的商品频率（需遍历交易的值，而非键）
    counter = Counter(i for items in transactions.values() for i in items)

    print("\n热销榜：")
    for item, count in counter.most_common(n):
        print(f"  {item}: {count}")
    print()


# Q10 购物车推荐
def task_q10_cart(graph) -> None:
    raw = input("输入购物车商品(逗号分隔，如：whole milk,bread,rolls/buns): ").strip()
    cart = [x.strip() for x in raw.split(",") if x.strip()]
    scores = Counter()

    for a in cart:
        for b, w in graph.get_neighbors(a).items():
            if b not in cart:
                scores[b] += w

    print("\n购物车推荐：")
    for item, score in scores.most_common(10):
        print(f"  {item} (权重={score})")
    print()


# ======================== 主程序 ========================

def main():
    print("=== 超市商品共购分析系统启动 ===\n")

    base_dir=os.path.dirname(os.path.abspath(__file__))
    data_path=os.path.join(base_dir,"data","Supermarket_dataset_PAI.csv")

    print("[加载数据...]")
    transactions=load_transactions_from_csv(data_path)
    graph=build_graph_from_transactions(transactions)
    print(f"数据行数:{len(transactions)}, 商品节点:{len(graph.graph)}\n")

    while True:
        print("""
=============== 菜单功能 ===============
 1. 查看与 bread 相关Top商品
 2. 全局最常见商品组合 Top-N
 3. 判断商品对关联强度
 4. 生成某商品 Ego 图
 5. 推荐与某商品一起买的商品
 6. BFS 查相关商品
 7. 全局中心性 Top-K
 8. 生成全局关系图
 9. 商品出现频率 Top-N
10. 购物车推荐
 0. 退出
=======================================
""")
        c=input("请选择编号：").strip()
        if c=="1": task_q1_items_with_bread(graph)
        elif c=="2": task_q2_global_top_pairs(graph)
        elif c=="3": task_q3_pair_strong_cooccurrence(graph)
        elif c=="4": task_q4_draw_ego_graph(graph,base_dir)
        elif c=="5": task_q5_recommend(graph)
        elif c=="6": task_q6_bfs(graph)
        elif c=="7": task_q7_central(graph)
        elif c=="8": task_q8_global_graph(graph,base_dir)
        elif c=="9": task_q9_frequency(transactions)
        elif c=="10":task_q10_cart(graph)
        elif c=="0": print("退出成功"); break
        else: print("无效功能，请重新输入。")


if __name__=="__main__":
    main()
