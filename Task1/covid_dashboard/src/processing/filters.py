"""
Data filtering utilities for COVID-19 dataset.
"""

import pandas as pd
import logging
from typing import List, Optional

logger = logging.getLogger(__name__)


class DataFilter:
    """Handles data filtering operations."""
    
    @staticmethod
    def filter_by_country(df: pd.DataFrame, countries: List[str]) -> pd.DataFrame:
        """
        Filter data by country/location.
        
        Args:
            df: Input DataFrame
            countries: List of country names to filter
            
        Returns:
            Filtered DataFrame
        """
        location_col = None
        for col in ['location', 'Location', 'country', 'Country']:
            if col in df.columns:
                location_col = col
                break
        
        if location_col is None:
            logger.warning("No location/country column found")
            return df
        
        df_filtered = df[df[location_col].isin(countries)]
        logger.info(f"Filtered to {len(countries)} countries, {len(df_filtered)} rows")
        return df_filtered
    
    @staticmethod
    def filter_by_date_range(df: pd.DataFrame, start_date: Optional[str] = None,
                           end_date: Optional[str] = None) -> pd.DataFrame:
        """
        Filter data by date range.
        
        Args:
            df: Input DataFrame
            start_date: Start date (format: 'YYYY-MM-DD')
            end_date: End date (format: 'YYYY-MM-DD')
            
        Returns:
            Filtered DataFrame
        """
        date_col = None
        for col in ['date', 'Date', 'DATE']:
            if col in df.columns:
                date_col = col
                break
        
        if date_col is None:
            logger.warning("No date column found")
            return df
        
        df_filtered = df.copy()
        df_filtered[date_col] = pd.to_datetime(df_filtered[date_col])
        
        if start_date:
            df_filtered = df_filtered[df_filtered[date_col] >= start_date]
            logger.info(f"Filtered to dates >= {start_date}")
        
        if end_date:
            df_filtered = df_filtered[df_filtered[date_col] <= end_date]
            logger.info(f"Filtered to dates <= {end_date}")
        
        logger.info(f"Date range filter resulted in {len(df_filtered)} rows")
        return df_filtered
    
    @staticmethod
    def filter_by_column_value(df: pd.DataFrame, column: str, 
                              values: List, operator: str = "in") -> pd.DataFrame:
        """
        Filter data by column values.
        
        Args:
            df: Input DataFrame
            column: Column name to filter
            values: List of values to filter by
            operator: Operator for filtering ('in', 'not_in', 'greater', 'less')
            
        Returns:
            Filtered DataFrame
        """
        if column not in df.columns:
            logger.warning(f"Column '{column}' not found")
            return df
        
        if operator == "in":
            df_filtered = df[df[column].isin(values)]
        elif operator == "not_in":
            df_filtered = df[~df[column].isin(values)]
        elif operator == "greater":
            df_filtered = df[df[column] > values[0]]
        elif operator == "less":
            df_filtered = df[df[column] < values[0]]
        else:
            logger.warning(f"Unknown operator: {operator}")
            return df
        
        logger.info(f"Filtered by {column} {operator} {values}, {len(df_filtered)} rows")
        return df_filtered
    
    @staticmethod
    def filter_columns(df: pd.DataFrame, columns: List[str]) -> pd.DataFrame:
        """
        Select specific columns from DataFrame.
        
        Args:
            df: Input DataFrame
            columns: List of column names to keep
            
        Returns:
            DataFrame with selected columns
        """
        valid_columns = [col for col in columns if col in df.columns]
        
        if len(valid_columns) < len(columns):
            missing = set(columns) - set(valid_columns)
            logger.warning(f"Columns not found: {missing}")
        
        df_filtered = df[valid_columns]
        logger.info(f"Selected {len(valid_columns)} columns")
        return df_filtered
    
    @staticmethod
    def filter_non_null(df: pd.DataFrame, columns: List[str]) -> pd.DataFrame:
        """
        Filter rows where specified columns are not null.
        
        Args:
            df: Input DataFrame
            columns: List of column names that must not be null
            
        Returns:
            Filtered DataFrame
        """
        df_filtered = df.copy()
        initial_count = len(df_filtered)
        
        for col in columns:
            if col in df_filtered.columns:
                df_filtered = df_filtered[df_filtered[col].notna()]
        
        removed = initial_count - len(df_filtered)
        logger.info(f"Filtered non-null rows, removed {removed} rows")
        return df_filtered
