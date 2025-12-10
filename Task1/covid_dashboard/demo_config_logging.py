"""
演示：配置和日志系统的作用
运行此文件查看配置和日志如何工作
"""

import sys
from pathlib import Path

# 添加src到路径
sys.path.insert(0, str(Path(__file__).parent / "src"))

from src import config
from src.logger_config import log_user_action
import logging

logger = logging.getLogger(__name__)

print("="*60)
print("  配置系统演示 (config.py)")
print("="*60)

# 演示1：路径配置的便利性
print("\n【演示1：统一的路径管理】")
print(f"✓ 数据文件位置: {config.COVID_DATA_FILE}")
print(f"✓ 数据库位置: {config.DB_PATH}")
print(f"✓ 图表输出位置: {config.CHARTS_DIR}")
print(f"✓ 日志文件位置: {config.LOG_FILE}")
print("\n💡 好处：只需改config.py一个地方，整个程序都更新！")

# 演示2：配置参数的作用
print("\n【演示2：应用配置】")
print(f"✓ 应用名称: {config.APP_NAME}")
print(f"✓ 应用版本: {config.APP_VERSION}")
print(f"✓ 日志级别: {config.LOG_LEVEL}")
print(f"✓ 图表尺寸: {config.DEFAULT_CHART_WIDTH}x{config.DEFAULT_CHART_HEIGHT}")
print("\n💡 好处：配置集中管理，易于维护和修改！")

print("\n" + "="*60)
print("  日志系统演示 (logger_config.py)")
print("="*60)

# 演示3：不同级别的日志
print("\n【演示3：日志级别】")
logger.info("✓ INFO: 正常信息，记录程序运行状态")
logger.warning("⚠ WARNING: 警告信息，需要注意但不影响运行")
logger.error("❌ ERROR: 错误信息，出现了问题")

print("\n💡 这些都被保存到了 logs/app.log 文件中！")

# 演示4：用户活动日志（任务要求）
print("\n【演示4：用户活动跟踪】")
log_user_action("启动程序", "用户开始使用系统")
log_user_action("加载数据", "文件: owid-covid-data.csv, 行数: 1000")
log_user_action("过滤数据", "国家: USA, 日期: 2023-01-01 到 2023-12-31")
log_user_action("导出结果", "格式: CSV, 文件名: filtered_data.csv")

print("✓ 用户活动已记录到 logs/user_activity.log")
print("\n💡 任务要求：记录所有用户活动 - 完成！")

print("\n" + "="*60)
print("  实际应用场景")
print("="*60)

print("""
【场景1：调试问题】
程序崩溃了？查看 app.log：
  2024-12-09 10:30:15 - ERROR - File not found: data.csv
  → 立即知道是文件路径问题！

【场景2：用户操作审计】
老师问：你的程序做了什么？查看 user_activity.log：
  2024-12-09 10:25:00 - USER_ACTION - Load Data - File: covid.csv
  2024-12-09 10:26:30 - USER_ACTION - Filter Data - Country: UK
  2024-12-09 10:28:00 - USER_ACTION - Export CSV - 500 rows
  → 清楚展示所有操作历史！

【场景3：性能优化】
哪个操作最慢？查看日志时间差：
  10:30:00 - 开始加载数据
  10:30:05 - 完成加载数据（5秒）
  → 知道需要优化加载速度！

【场景4：更换环境】
换了电脑？只需修改 config.py 的 BASE_DIR
程序其他地方完全不用改！
""")

print("\n" + "="*60)
print("  查看日志文件")
print("="*60)

print("\n现在可以查看以下文件：")
print(f"1. {config.LOG_FILE} - 应用日志")
print(f"2. {config.USER_ACTIVITY_LOG} - 用户活动日志")

print("\n✅ 步骤1完成：配置与基础设施已就绪！")
print("🎯 下一步：开始实现数据加载功能 (TDD方式)\n")
