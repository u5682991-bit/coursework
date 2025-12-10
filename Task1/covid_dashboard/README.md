# COVID-19 Dashboard

A comprehensive data analysis and visualization system for COVID-19 data from Our World in Data (OWID).

## 📋 Features

- **Data Loading & Storage**: Load COVID-19 data from CSV files and store in SQLite database
- **Data Processing**: Clean, filter, and summarize COVID-19 statistics
- **Visualizations**: Interactive charts and maps using Plotly
- **CLI Interface**: Command-line interface for data analysis
- **Web UI**: Streamlit-based web dashboard for interactive exploration
- **Testing**: Comprehensive test suite with pytest

## 📁 Project Structure

```
covid_dashboard/
├─ data/                    # Data storage
│  ├─ raw/                 # Raw CSV data files
│  ├─ processed/           # Processed data files
│  └─ db/                  # SQLite database files
│
├─ src/                     # Source code
│  ├─ data_access/         # Data loading and database management
│  ├─ processing/          # Data cleaning, filtering, summarization
│  ├─ presentation/        # CLI, charts, and tables
│  └─ ui/                  # Web UI (Streamlit)
│
├─ tests/                   # Unit tests
├─ logs/                    # Application logs
├─ output/                  # Generated charts and exports
├─ notebooks/              # Jupyter notebooks for EDA
└─ docs/                   # Documentation
```

## 🚀 Installation

1. **Clone or download the project**

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Place data file**:
   - Copy `owid-covid-data.csv` to `data/raw/` directory

## 💻 Usage

### Command-Line Interface

Run the CLI application:
```bash
python main.py
```

Available commands:
```bash
# Load data
python main.py load --source csv

# Analyze data
python main.py analyze --country USA UK --metric total_cases

# Create visualizations
python main.py visualize --type line --country USA

# Export data
python main.py export --format csv --output results.csv
```

### Web Dashboard

Launch the Streamlit web interface:
```bash
streamlit run app_streamlit.py
```

Then open your browser to `http://localhost:8501`

## 🧪 Testing

Run the test suite:
```bash
pytest tests/
```

Run with coverage:
```bash
pytest tests/ --cov=src --cov-report=html
```

## 📊 Key Modules

### Data Access
- `loader.py`: Load data from CSV files
- `db_manager.py`: SQLite database operations

### Processing
- `cleaning.py`: Data cleaning utilities
- `filters.py`: Data filtering functions
- `summaries.py`: Statistical summaries and aggregations

### Presentation
- `cli.py`: Command-line interface
- `charts.py`: Chart generation with Plotly
- `tables.py`: Table formatting and display

### UI
- `web_streamlit.py`: Streamlit web application

## 📝 Configuration

Configuration settings are in `src/config.py`:
- Data directories
- Database paths
- Logging settings
- Chart defaults

## 📖 Documentation

See the `docs/` directory for:
- Task 1 Report: `report_task1.md`
- UML Diagrams: `uml/`
- Design Notes: `design_notes.md`

## 🔧 Development

### Adding New Features

1. Implement in appropriate module under `src/`
2. Add unit tests in `tests/`
3. Update documentation

### Running in Development Mode

```bash
# Enable verbose logging
python main.py --verbose

# Run specific tests
pytest tests/test_loader.py -v
```

## 📄 License

This project is for educational purposes.

## 👥 Contributors

- Your Name

## 🙏 Acknowledgments

- Data source: [Our World in Data](https://ourworldindata.org/coronavirus)
- Built with Python, Pandas, Plotly, and Streamlit
