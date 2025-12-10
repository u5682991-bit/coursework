"""
Data cleaning utilities for COVID-19 dataset.
"""

import pandas as pd
import numpy as np
import logging

logger = logging.getLogger(__name__)


class DataCleaner:
    """Handles data cleaning operations."""
    
    @staticmethod
    def remove_duplicates(df: pd.DataFrame) -> pd.DataFrame:
        """
        Remove duplicate rows from DataFrame.
        
        Args:
            df: Input DataFrame
            
        Returns:
            DataFrame with duplicates removed
        """
        initial_count = len(df)
        df_clean = df.drop_duplicates()
        removed = initial_count - len(df_clean)
        
        if removed > 0:
            logger.info(f"Removed {removed} duplicate rows")
        
        return df_clean
    
    @staticmethod
    def handle_missing_values(df: pd.DataFrame, strategy: str = "drop",
                            threshold: float = 0.5) -> pd.DataFrame:
        """
        Handle missing values in DataFrame.
        
        Args:
            df: Input DataFrame
            strategy: Strategy for handling missing values ('drop', 'fill', 'keep')
            threshold: For 'drop' strategy, drop columns with more than this proportion of NaN
            
        Returns:
            DataFrame with missing values handled
        """
        df_clean = df.copy()
        
        if strategy == "drop":
            # Drop columns with too many missing values
            missing_ratio = df_clean.isnull().sum() / len(df_clean)
            cols_to_drop = missing_ratio[missing_ratio > threshold].index
            df_clean = df_clean.drop(columns=cols_to_drop)
            
            if len(cols_to_drop) > 0:
                logger.info(f"Dropped columns with >{threshold*100}% missing: {list(cols_to_drop)}")
            
            # Drop rows with any remaining missing values
            initial_count = len(df_clean)
            df_clean = df_clean.dropna()
            removed = initial_count - len(df_clean)
            
            if removed > 0:
                logger.info(f"Dropped {removed} rows with missing values")
        
        elif strategy == "fill":
            # Fill numeric columns with median, categorical with mode
            for col in df_clean.columns:
                if df_clean[col].dtype in [np.float64, np.int64]:
                    df_clean[col].fillna(df_clean[col].median(), inplace=True)
                else:
                    df_clean[col].fillna(df_clean[col].mode()[0] if not df_clean[col].mode().empty else "Unknown", 
                                       inplace=True)
            logger.info("Filled missing values")
        
        return df_clean
    
    @staticmethod
    def convert_data_types(df: pd.DataFrame) -> pd.DataFrame:
        """
        Convert columns to appropriate data types.
        
        Args:
            df: Input DataFrame
            
        Returns:
            DataFrame with converted data types
        """
        df_clean = df.copy()
        
        # Convert date column if it exists
        date_columns = ['date', 'Date', 'DATE']
        for col in date_columns:
            if col in df_clean.columns:
                df_clean[col] = pd.to_datetime(df_clean[col], errors='coerce')
                logger.info(f"Converted '{col}' to datetime")
        
        return df_clean
    
    @staticmethod
    def remove_outliers(df: pd.DataFrame, columns: list, 
                       method: str = "iqr", threshold: float = 1.5) -> pd.DataFrame:
        """
        Remove outliers from specified columns.
        
        Args:
            df: Input DataFrame
            columns: List of column names to check for outliers
            method: Method for outlier detection ('iqr' or 'zscore')
            threshold: Threshold for outlier detection
            
        Returns:
            DataFrame with outliers removed
        """
        df_clean = df.copy()
        initial_count = len(df_clean)
        
        for col in columns:
            if col not in df_clean.columns:
                continue
            
            if method == "iqr":
                Q1 = df_clean[col].quantile(0.25)
                Q3 = df_clean[col].quantile(0.75)
                IQR = Q3 - Q1
                lower_bound = Q1 - threshold * IQR
                upper_bound = Q3 + threshold * IQR
                df_clean = df_clean[(df_clean[col] >= lower_bound) & 
                                  (df_clean[col] <= upper_bound)]
            
            elif method == "zscore":
                z_scores = np.abs((df_clean[col] - df_clean[col].mean()) / df_clean[col].std())
                df_clean = df_clean[z_scores < threshold]
        
        removed = initial_count - len(df_clean)
        if removed > 0:
            logger.info(f"Removed {removed} outlier rows")
        
        return df_clean
