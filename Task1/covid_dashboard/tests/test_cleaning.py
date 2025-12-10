"""
Tests for the DataCleaner class.
"""

import pytest
import pandas as pd
import numpy as np
from src.processing.cleaning import DataCleaner


class TestDataCleaner:
    """Test cases for DataCleaner."""
    
    def test_remove_duplicates(self):
        """Test removing duplicate rows."""
        df = pd.DataFrame({
            'A': [1, 2, 2, 3],
            'B': ['a', 'b', 'b', 'c']
        })
        
        result = DataCleaner.remove_duplicates(df)
        assert len(result) == 3
        assert not result.duplicated().any()
    
    def test_handle_missing_values_drop(self):
        """Test handling missing values with drop strategy."""
        df = pd.DataFrame({
            'A': [1, 2, np.nan, 4],
            'B': [5, np.nan, 7, 8],
            'C': [9, 10, 11, 12]
        })
        
        result = DataCleaner.handle_missing_values(df, strategy='drop', threshold=0.5)
        assert result.isnull().sum().sum() == 0
    
    def test_handle_missing_values_fill(self):
        """Test handling missing values with fill strategy."""
        df = pd.DataFrame({
            'A': [1.0, 2.0, np.nan, 4.0],
            'B': ['a', 'b', np.nan, 'd']
        })
        
        result = DataCleaner.handle_missing_values(df, strategy='fill')
        assert result.isnull().sum().sum() == 0
    
    def test_convert_data_types(self):
        """Test data type conversion."""
        df = pd.DataFrame({
            'date': ['2020-01-01', '2020-01-02'],
            'value': [1, 2]
        })
        
        result = DataCleaner.convert_data_types(df)
        assert pd.api.types.is_datetime64_any_dtype(result['date'])
    
    def test_remove_outliers_iqr(self):
        """Test removing outliers using IQR method."""
        df = pd.DataFrame({
            'value': [1, 2, 3, 4, 5, 100]  # 100 is an outlier
        })
        
        result = DataCleaner.remove_outliers(df, ['value'], method='iqr')
        assert 100 not in result['value'].values
    
    def test_remove_outliers_zscore(self):
        """Test removing outliers using z-score method."""
        df = pd.DataFrame({
            'value': [1, 2, 3, 4, 5, 100]  # 100 is an outlier
        })
        
        result = DataCleaner.remove_outliers(df, ['value'], method='zscore', threshold=3)
        assert len(result) < len(df)
