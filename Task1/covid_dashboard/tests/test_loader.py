"""
Tests for DataLoader class.
"""

import pytest
import pandas as pd
from pathlib import Path
from src.data_access.loader import DataLoader


class TestDataLoader:
    
    def test_initialization(self, temp_csv_file):
        # verify initialization is correct
        loader = DataLoader(temp_csv_file)
        assert loader.file_path == temp_csv_file
        assert loader._data is None
    
    def test_load_data_success(self, temp_csv_file):
        # load CSV file and check data structure
        loader = DataLoader(temp_csv_file)
        df = loader.load_data()
        
        assert isinstance(df, pd.DataFrame)
        assert len(df) > 0
        assert 'location' in df.columns
    
    def test_load_data_file_not_found(self):
        # raise exception when file doesn't exist
        loader = DataLoader(Path("nonexistent.csv"))
        
        with pytest.raises(FileNotFoundError):
            loader.load_data()
    
    def test_data_property(self, temp_csv_file):
        # verify caching and lazy loading
        loader = DataLoader(temp_csv_file)
        
        df1 = loader.data
        assert isinstance(df1, pd.DataFrame)
        
        # second access should return same cached object
        df2 = loader.data
        assert df1 is df2
    
    def test_get_columns(self, temp_csv_file):
        # get list of column names
        loader = DataLoader(temp_csv_file)
        columns = loader.get_columns()
        
        assert isinstance(columns, list)
        assert 'location' in columns
        assert 'date' in columns
    
    def test_get_shape(self, temp_csv_file):
        # check dataset dimensions
        loader = DataLoader(temp_csv_file)
        shape = loader.get_shape()
        
        assert isinstance(shape, tuple)
        assert len(shape) == 2
        assert shape[0] > 0  # rows
        assert shape[1] > 0  # columns
