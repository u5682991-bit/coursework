"""
Tests for the DataSummarizer class.
"""

import pytest
import pandas as pd
from src.processing.summaries import DataSummarizer


class TestDataSummarizer:
    """Test cases for DataSummarizer."""
    
    def test_get_basic_stats(self, sample_covid_data):
        """Test getting basic statistics."""
        result = DataSummarizer.get_basic_stats(sample_covid_data)
        
        assert isinstance(result, pd.DataFrame)
        assert 'total_cases' in result.columns
        assert 'mean' in result.index
    
    def test_aggregate_by_country(self, sample_covid_data):
        """Test aggregating by country."""
        result = DataSummarizer.aggregate_by_country(
            sample_covid_data,
            metrics=['total_cases', 'total_deaths'],
            agg_func='sum'
        )
        
        assert len(result) == 3  # USA, UK, China
        assert 'location' in result.columns
        assert 'total_cases' in result.columns
    
    def test_aggregate_by_date(self, sample_covid_data):
        """Test aggregating by date."""
        result = DataSummarizer.aggregate_by_date(
            sample_covid_data,
            metrics=['total_cases'],
            freq='D',
            agg_func='sum'
        )
        
        assert isinstance(result, pd.DataFrame)
        assert 'date' in result.columns
    
    def test_calculate_rolling_average(self, sample_covid_data):
        """Test calculating rolling average."""
        result = DataSummarizer.calculate_rolling_average(
            sample_covid_data,
            column='total_cases',
            window=2
        )
        
        assert 'total_cases_rolling_2d' in result.columns
        assert len(result) == len(sample_covid_data)
    
    def test_get_top_n(self, sample_covid_data):
        """Test getting top N rows."""
        result = DataSummarizer.get_top_n(
            sample_covid_data,
            column='total_cases',
            n=2
        )
        
        assert len(result) == 2
        assert result['total_cases'].iloc[0] >= result['total_cases'].iloc[1]
    
    def test_calculate_growth_rate(self, sample_covid_data):
        """Test calculating growth rate."""
        result = DataSummarizer.calculate_growth_rate(
            sample_covid_data,
            column='total_cases',
            periods=1
        )
        
        assert 'total_cases_growth_rate' in result.columns
        assert len(result) == len(sample_covid_data)
