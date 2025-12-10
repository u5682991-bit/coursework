"""
Pytest configuration and fixtures.
"""

import pytest
import pandas as pd
from pathlib import Path


@pytest.fixture
def sample_covid_data():
    """Create sample COVID-19 data for testing."""
    data = {
        'location': ['USA', 'USA', 'UK', 'UK', 'China'],
        'date': ['2020-01-01', '2020-01-02', '2020-01-01', '2020-01-02', '2020-01-01'],
        'total_cases': [100, 150, 50, 75, 200],
        'total_deaths': [5, 10, 2, 5, 8],
        'new_cases': [100, 50, 50, 25, 200],
        'new_deaths': [5, 5, 2, 3, 8]
    }
    return pd.DataFrame(data)


@pytest.fixture
def temp_csv_file(tmp_path, sample_covid_data):
    """Create a temporary CSV file with sample data."""
    file_path = tmp_path / "test_data.csv"
    sample_covid_data.to_csv(file_path, index=False)
    return file_path


@pytest.fixture
def temp_db_file(tmp_path):
    """Create a temporary database file path."""
    return tmp_path / "test_db.db"
