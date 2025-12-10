import csv
from typing import Dict, List, Tuple
from .graph import MarketBasketGraph


def load_transactions_from_csv(csv_path: str) -> Dict[Tuple[str, str], List[str]]:
    """
    从 CSV 文件读取原始超市交易数据，并按 (Member_number, Date) 聚合成交易。

    返回结构：
        {
            (member_number, date): ["whole milk", "yogurt", "rolls/buns", ...],
            ...
        }

    其中每个 key 表示一笔交易（某顾客在某天的购买行为），
    value 是商品列表，会用于后续构建共购图。
    """
    transactions: Dict[Tuple[str, str], List[str]] = {}

    with open(csv_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        for row in reader:
            member = row["Member_number"].strip()
            date = row["Date"].strip()
            item = row["itemDescription"].strip()

            tx_id = (member, date)

            # 新交易则创建列表
            if tx_id not in transactions:
                transactions[tx_id] = []

            # 避免空值商品写入
            if item:
                transactions[tx_id].append(item)

    return transactions


def build_graph_from_transactions(transactions: Dict[Tuple[str, str], List[str]]) -> MarketBasketGraph:
    """
    根据聚合后的交易字典构建 MarketBasketGraph 图结构。

    处理流程：
        1. 遍历每一笔交易
        2. 对商品做去重（避免同一商品重复计数）
        3. 调用 graph.add_transaction(items) 生成共购关系

    返回：
        已构建好的 MarketBasketGraph 对象
    """
    graph = MarketBasketGraph()

    for tx_id, items in transactions.items():
        # 同一交易内若某商品重复出现，只应算一次共购
        unique_items = list(set(items))

        if len(unique_items) > 1:
            graph.add_transaction(unique_items)

    return graph


# --------- 快速测试（可选） ---------
# 仅用于你单独运行该文件时验证，无需写进报告
if __name__ == "__main__":
    path = "data/Supermarket_dataset_PAI.csv"
    tx = load_transactions_from_csv(path)
    print(f"读取交易数：{len(tx)}")

    graph = build_graph_from_transactions(tx)
    print(f"构建图节点数：{len(graph.graph)}")
    print(graph)
