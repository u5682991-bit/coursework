# COVID-19 Dashboard - Quick Start Guide

## 🚀 快速开始

### 1. 检查项目结构

项目已创建完成，包含以下主要组件：
- ✅ 数据目录（data/）
- ✅ 源代码（src/）
- ✅ 测试套件（tests/）
- ✅ 文档（docs/）
- ✅ Jupyter Notebook（notebooks/）
- ✅ 主程序（main.py）
- ✅ Web UI（app_streamlit.py）

### 2. 安装依赖

```bash
# 创建虚拟环境（推荐）
python -m venv venv

# 激活虚拟环境
# Windows PowerShell:
.\venv\Scripts\Activate.ps1

# 安装依赖包
pip install -r requirements.txt
```

### 3. 验证数据文件

确保数据文件位于正确位置：
```
covid_dashboard/data/raw/owid-covid-data.csv
```

### 4. 运行应用程序

#### 方式一：命令行界面（CLI）

```bash
# 运行主程序
python main.py

# 显示帮助
python main.py --help

# 加载数据
python main.py load --source csv

# 查看详细输出
python main.py --verbose
```

#### 方式二：Web界面（Streamlit）

```bash
# 启动Web应用
streamlit run app_streamlit.py
```

然后在浏览器中打开：`http://localhost:8501`

### 5. 运行测试

```bash
# 运行所有测试
pytest tests/

# 运行特定测试文件
pytest tests/test_loader.py

# 显示详细输出
pytest tests/ -v

# 生成覆盖率报告
pytest tests/ --cov=src --cov-report=html
```

### 6. 探索数据（Jupyter Notebook）

```bash
# 启动Jupyter
jupyter notebook

# 或使用JupyterLab
jupyter lab
```

然后打开：`notebooks/eda_covid.ipynb`

## 📋 常见任务

### 加载和清理数据

```python
from src.data_access.loader import DataLoader
from src.processing.cleaning import DataCleaner
from src.config import COVID_DATA_FILE

# 加载数据
loader = DataLoader(COVID_DATA_FILE)
df = loader.load_data()

# 清理数据
df_clean = DataCleaner.remove_duplicates(df)
df_clean = DataCleaner.handle_missing_values(df_clean, strategy='drop')
```

### 过滤数据

```python
from src.processing.filters import DataFilter

# 按国家过滤
df_usa = DataFilter.filter_by_country(df, ['United States'])

# 按日期范围过滤
df_2023 = DataFilter.filter_by_date_range(df, 
                                          start_date='2023-01-01',
                                          end_date='2023-12-31')
```

### 生成统计摘要

```python
from src.processing.summaries import DataSummarizer

# 基本统计
stats = DataSummarizer.get_basic_stats(df)

# 按国家聚合
country_totals = DataSummarizer.aggregate_by_country(
    df, 
    metrics=['total_cases', 'total_deaths'],
    agg_func='max'
)
```

### 创建可视化

```python
from src.presentation.charts import ChartGenerator
from src.config import CHARTS_DIR

# 创建图表生成器
chart_gen = ChartGenerator(output_dir=CHARTS_DIR)

# 创建折线图
fig = chart_gen.create_line_chart(
    df, 
    x='date', 
    y='total_cases',
    color='location',
    title='COVID-19 Cases Over Time'
)

# 保存图表
chart_gen.save_chart(fig, 'cases_timeline.html')

# 显示图表
chart_gen.show_chart(fig)
```

### 使用数据库

```python
from src.data_access.db_manager import DatabaseManager
from src.config import DB_PATH

# 使用上下文管理器
with DatabaseManager(DB_PATH) as db:
    # 保存数据
    db.save_dataframe(df, 'covid_data')
    
    # 加载数据
    loaded_df = db.load_dataframe('covid_data')
    
    # 执行查询
    result = db.execute_query(
        "SELECT location, MAX(total_cases) as max_cases "
        "FROM covid_data GROUP BY location"
    )
```

## 🔧 故障排除

### 问题1：找不到模块
```bash
# 确保安装了所有依赖
pip install -r requirements.txt

# 检查Python路径
python -c "import sys; print('\n'.join(sys.path))"
```

### 问题2：数据文件未找到
```bash
# 检查文件是否存在
ls data/raw/owid-covid-data.csv

# 如果不存在，从原始位置复制
Copy-Item owid-covid-data.csv covid_dashboard/data/raw/
```

### 问题3：Streamlit端口已被占用
```bash
# 使用不同端口
streamlit run app_streamlit.py --server.port 8502
```

## 📚 更多资源

- **完整文档**：查看 `docs/` 目录
- **测试示例**：查看 `tests/` 目录
- **API文档**：查看各模块的docstring

## 💡 开发建议

1. **使用虚拟环境**：避免依赖冲突
2. **编写测试**：为新功能添加测试
3. **查看日志**：检查 `logs/app.log` 了解详情
4. **版本控制**：使用Git跟踪更改

## ✅ 验证安装

运行以下命令验证安装：

```python
# test_installation.py
import sys
print(f"Python version: {sys.version}")

try:
    import pandas as pd
    print(f"✓ Pandas {pd.__version__}")
except ImportError:
    print("✗ Pandas not installed")

try:
    import plotly
    print(f"✓ Plotly {plotly.__version__}")
except ImportError:
    print("✗ Plotly not installed")

try:
    import streamlit
    print(f"✓ Streamlit {streamlit.__version__}")
except ImportError:
    print("✗ Streamlit not installed")

try:
    import pytest
    print(f"✓ Pytest {pytest.__version__}")
except ImportError:
    print("✗ Pytest not installed")

print("\n✅ Installation check complete!")
```

保存为 `test_installation.py` 并运行：
```bash
python test_installation.py
```

---

**需要帮助？** 查看 `README.md` 或 `docs/` 目录获取更多信息。

祝您使用愉快！🎉
