"""
Tests for the DataFilter class.
"""

import pytest
import pandas as pd
from src.processing.filters import DataFilter


class TestDataFilter:
    """Test cases for DataFilter."""
    
    def test_filter_by_country(self, sample_covid_data):
        """Test filtering by country."""
        result = DataFilter.filter_by_country(sample_covid_data, ['USA'])
        
        assert len(result) == 2
        assert all(result['location'] == 'USA')
    
    def test_filter_by_date_range(self, sample_covid_data):
        """Test filtering by date range."""
        result = DataFilter.filter_by_date_range(
            sample_covid_data,
            start_date='2020-01-01',
            end_date='2020-01-01'
        )
        
        assert len(result) == 3  # Three entries on 2020-01-01
    
    def test_filter_by_column_value_in(self, sample_covid_data):
        """Test filtering by column value with 'in' operator."""
        result = DataFilter.filter_by_column_value(
            sample_covid_data,
            'location',
            ['USA', 'UK'],
            operator='in'
        )
        
        assert len(result) == 4
        assert all(result['location'].isin(['USA', 'UK']))
    
    def test_filter_by_column_value_greater(self, sample_covid_data):
        """Test filtering by column value with 'greater' operator."""
        result = DataFilter.filter_by_column_value(
            sample_covid_data,
            'total_cases',
            [100],
            operator='greater'
        )
        
        assert all(result['total_cases'] > 100)
    
    def test_filter_columns(self, sample_covid_data):
        """Test selecting specific columns."""
        result = DataFilter.filter_columns(
            sample_covid_data,
            ['location', 'total_cases']
        )
        
        assert list(result.columns) == ['location', 'total_cases']
        assert len(result) == len(sample_covid_data)
    
    def test_filter_non_null(self):
        """Test filtering non-null rows."""
        df = pd.DataFrame({
            'A': [1, 2, None, 4],
            'B': [5, None, 7, 8]
        })
        
        result = DataFilter.filter_non_null(df, ['A', 'B'])
        assert len(result) == 2  # Only two rows without nulls
