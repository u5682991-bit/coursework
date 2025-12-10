"""
Data summarization utilities for COVID-19 dataset.
"""

import pandas as pd
import numpy as np
import logging
from typing import List, Optional

logger = logging.getLogger(__name__)


class DataSummarizer:
    """Handles data summarization and aggregation operations."""
    
    @staticmethod
    def get_basic_stats(df: pd.DataFrame) -> pd.DataFrame:
        """
        Get basic statistics for numeric columns.
        
        Args:
            df: Input DataFrame
            
        Returns:
            DataFrame with basic statistics
        """
        stats = df.describe()
        logger.info("Generated basic statistics")
        return stats
    
    @staticmethod
    def aggregate_by_country(df: pd.DataFrame, 
                           metrics: List[str],
                           agg_func: str = "sum") -> pd.DataFrame:
        """
        Aggregate data by country.
        
        Args:
            df: Input DataFrame
            metrics: List of metric columns to aggregate
            agg_func: Aggregation function ('sum', 'mean', 'max', 'min')
            
        Returns:
            Aggregated DataFrame
        """
        location_col = None
        for col in ['location', 'Location', 'country', 'Country']:
            if col in df.columns:
                location_col = col
                break
        
        if location_col is None:
            logger.warning("No location/country column found")
            return df
        
        valid_metrics = [m for m in metrics if m in df.columns]
        
        if not valid_metrics:
            logger.warning("No valid metrics found")
            return df
        
        agg_dict = {metric: agg_func for metric in valid_metrics}
        df_agg = df.groupby(location_col).agg(agg_dict).reset_index()
        
        logger.info(f"Aggregated data by country using {agg_func}")
        return df_agg
    
    @staticmethod
    def aggregate_by_date(df: pd.DataFrame,
                         metrics: List[str],
                         freq: str = "D",
                         agg_func: str = "sum") -> pd.DataFrame:
        """
        Aggregate data by date with specified frequency.
        
        Args:
            df: Input DataFrame
            metrics: List of metric columns to aggregate
            freq: Frequency for resampling ('D'=daily, 'W'=weekly, 'M'=monthly)
            agg_func: Aggregation function
            
        Returns:
            Aggregated DataFrame
        """
        date_col = None
        for col in ['date', 'Date', 'DATE']:
            if col in df.columns:
                date_col = col
                break
        
        if date_col is None:
            logger.warning("No date column found")
            return df
        
        df_copy = df.copy()
        df_copy[date_col] = pd.to_datetime(df_copy[date_col])
        df_copy = df_copy.set_index(date_col)
        
        valid_metrics = [m for m in metrics if m in df_copy.columns]
        
        if not valid_metrics:
            logger.warning("No valid metrics found")
            return df
        
        agg_dict = {metric: agg_func for metric in valid_metrics}
        df_agg = df_copy[valid_metrics].resample(freq).agg(agg_dict).reset_index()
        
        logger.info(f"Aggregated data by date with frequency {freq}")
        return df_agg
    
    @staticmethod
    def calculate_rolling_average(df: pd.DataFrame,
                                 column: str,
                                 window: int = 7) -> pd.DataFrame:
        """
        Calculate rolling average for a column.
        
        Args:
            df: Input DataFrame
            column: Column name to calculate rolling average
            window: Window size for rolling calculation
            
        Returns:
            DataFrame with rolling average column added
        """
        if column not in df.columns:
            logger.warning(f"Column '{column}' not found")
            return df
        
        df_result = df.copy()
        df_result[f"{column}_rolling_{window}d"] = df_result[column].rolling(
            window=window, min_periods=1
        ).mean()
        
        logger.info(f"Calculated {window}-day rolling average for '{column}'")
        return df_result
    
    @staticmethod
    def get_top_n(df: pd.DataFrame,
                 column: str,
                 n: int = 10,
                 ascending: bool = False) -> pd.DataFrame:
        """
        Get top N rows by column value.
        
        Args:
            df: Input DataFrame
            column: Column to sort by
            n: Number of top rows to return
            ascending: Sort order
            
        Returns:
            DataFrame with top N rows
        """
        if column not in df.columns:
            logger.warning(f"Column '{column}' not found")
            return df
        
        df_top = df.nlargest(n, column) if not ascending else df.nsmallest(n, column)
        logger.info(f"Retrieved top {n} rows by '{column}'")
        return df_top
    
    @staticmethod
    def calculate_growth_rate(df: pd.DataFrame,
                            column: str,
                            periods: int = 1) -> pd.DataFrame:
        """
        Calculate growth rate for a column.
        
        Args:
            df: Input DataFrame
            column: Column name to calculate growth rate
            periods: Number of periods for growth rate calculation
            
        Returns:
            DataFrame with growth rate column added
        """
        if column not in df.columns:
            logger.warning(f"Column '{column}' not found")
            return df
        
        df_result = df.copy()
        df_result[f"{column}_growth_rate"] = df_result[column].pct_change(periods=periods) * 100
        
        logger.info(f"Calculated growth rate for '{column}'")
        return df_result
