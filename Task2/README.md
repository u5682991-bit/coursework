# Market Basket Analysis & Recommendation System

基于 `Supermarket_dataset_PAI.csv` 构建无向加权商品共购图，完成共购统计、推荐、频繁商品对分析、BFS 遍历、可视化和命令行交互，并提供单元与集成测试。

---

## 项目结构

```
Task2/
├─ data/
│  └─ Supermarket_dataset_PAI.csv      # 超市交易原始数据（14,963行，167种商品）
├─ src/                                # 核心实现模块
│  ├─ graph.py                         # 无向加权图实现
│  │                                   #   - add_cooccurrence(): 记录共购关系
│  │                                   #   - add_transaction(): 处理单笔交易
│  │                                   #   - _selection_sort_pairs(): 选择排序（O(n²)）
│  │                                   #   - get_top_cooccurring_items(): Top-K 推荐
│  │                                   #   - bfs_related_items(): BFS 图遍历
│  │                                   #   - get_global_top_pairs(): 频繁对挖掘
│  ├─ io_utils.py                      # 数据加载与处理
│  │                                   #   - load_transactions_from_csv(): CSV解析
│  │                                   #   - build_graph_from_transactions(): 交易聚合 + 图构建
│  ├─ analysis.py                      # 分析输出接口
│  │                                   #   - show_item_neighbors(): 邻居查询
│  │                                   #   - show_item_recommendations(): 推荐输出
│  │                                   #   - show_bfs_related(): BFS 输出
│  │                                   #   - show_global_top_pairs(): 频繁对输出
│  ├─ visualization.py                 # 图形化可视化（NetworkX + Matplotlib）
│  │                                   #   - draw_global_graph(): 全局共购网络
│  │                                   #   - draw_ego_graph_for_item(): Ego 子网络
├─ tests/                              # 单元与集成测试（23项，100%通过）
│  ├─ test_graph.py                    # 图结构、排序、推荐、BFS 单元测试
│  ├─ test_analysis_output.py          # 输出格式验证
│  ├─ test_integration.py              # CSV→Graph→分析 流程测试
│  ├─ test_full_integration.py         # 端到端集成验证
│  ├─ test_visualization.py            # 可视化功能验证
├─ main.py                             # 主程序入口（10 项菜单功能 + 交互)
└─ README.md                           # 项目文档
```

**文件职责说明：**
- **graph.py** (212行)：核心数据结构，实现无向加权图及所有算法
- **io_utils.py** (47行)：数据管道，负责 CSV 解析和图初始化
- **analysis.py** (115行)：接口层，提供统一的输出函数
- **visualization.py** (97行)：可视化层，生成 PNG 网络图
- **main.py** (186行)：交互层，10 项菜单功能和用户交互

---

## 数据建模设计

| 图概念 | 对应含义 |
| --- | --- |
| 节点 Node | 商品 itemDescription |
| 边 Edge | 同一交易中共同出现 |
| 权重 Weight | 共购次数 |
| 图存储结构 | `dict[str][dict[str]int]` 邻接表 |

示例：whole milk -> { rolls/buns:209, soda:174, yogurt:167, ... }

---

## 已实现功能（10 项）

| 编号 | 功能 | 对应菜单 |
| --- | --- | --- |
| 1 | 查询 bread 相关的 Top-K 商品 | 1 |
| 2 | 全局最频繁商品对 Top-N 挖掘 | 2 |
| 3 | 判断两商品是否强关联（权重与排名） | 3 |
| 4 | 生成某商品 Ego Graph 局部图 | 4 |
| 5 | 推荐与某商品一起购买的商品 Top-K | 5 |
| 6 | BFS 图遍历查找关联商品 | 6 |
| 7 | 全局中心性分析（Top-K 核心商品） | 7 |
| 8 | 生成全局共购网络图 | 8 |
| 9 | 商品出现频率统计（热销榜） Top-N | 9 |
| 10 | 购物车智能推荐 | 10 |

---

## 运行程序

在项目根目录执行：

```bash
python main.py
```

菜单示例：

```
========= Market Basket Analysis MENU =========
1. 查看某商品的共购邻居
2. 查看某商品 Top-K 推荐
3. BFS 查询商品关联网络
4. 全局频繁商品对 Top-K
5. 打印某商品信息
6. 全局最常出现商品排行
7. 判断两商品是否强关联
8. 生成全局网络图 PNG
9. 生成某商品 Ego-Network PNG
10. 自动回答课程指定三大业务问题
0. 退出系统
==================================================
```

---

## 可视化输出

依赖：`pip install networkx matplotlib`

可生成：

| 图类型 | 说明 | 示例文件 |
| --- | --- | --- |
| 全局共购网络图 | 展示商品整体关系 | `market_graph.png` |
| Ego 网络图 | 以某商品为中心的子图 | `ego_whole_milk.png` |

---

## 测试说明

运行全部测试：

```bash
python -m unittest discover -s tests
```

测试覆盖：

| 测试文件 | 验证内容 |
| --- | --- |
| test_graph.py | 图结构、边权、推荐、BFS 单元测试 |
| test_analysis_output.py | 文本输出格式 |
| test_integration.py | CSV→Graph→分析流程 |
| test_full_integration.py | 菜单功能的集成验证 |
| test_visualization.py | 可视化验证 |
---

## 成果总结

- 构建无向加权共购网络
- 完成推荐、BFS 遍历、频繁对挖掘
- 实现 10 项交互分析功能
- 支持可视化输出与关联分析
- 单元与集成测试健全
- 结构清晰，便于提交评估
