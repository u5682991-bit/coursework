"""
Database manager for storing and retrieving COVID-19 data from SQLite.
"""

import sqlite3
import pandas as pd
import logging
from pathlib import Path
from typing import Optional

logger = logging.getLogger(__name__)


class DatabaseManager:
    """Manages SQLite database operations for COVID-19 data."""
    
    def __init__(self, db_path: Path):
        """
        Initialize the DatabaseManager.
        
        Args:
            db_path: Path to the SQLite database file
        """
        self.db_path = db_path
        self.connection: Optional[sqlite3.Connection] = None
    
    def connect(self):
        """Establish connection to the database."""
        try:
            self.connection = sqlite3.connect(self.db_path)
            logger.info(f"Connected to database: {self.db_path}")
        except Exception as e:
            logger.error(f"Error connecting to database: {e}")
            raise
    
    def close(self):
        """Close the database connection."""
        if self.connection:
            self.connection.close()
            logger.info("Database connection closed")
    
    def save_dataframe(self, df: pd.DataFrame, table_name: str, 
                       if_exists: str = "replace"):
        """
        Save a DataFrame to the database.
        
        Args:
            df: DataFrame to save
            table_name: Name of the table
            if_exists: How to behave if table exists ('fail', 'replace', 'append')
        """
        try:
            if not self.connection:
                self.connect()
            
            df.to_sql(table_name, self.connection, if_exists=if_exists, index=False)
            logger.info(f"Saved {len(df)} rows to table '{table_name}'")
        except Exception as e:
            logger.error(f"Error saving data to database: {e}")
            raise
    
    def load_dataframe(self, table_name: str) -> pd.DataFrame:
        """
        Load a DataFrame from the database.
        
        Args:
            table_name: Name of the table to load
            
        Returns:
            DataFrame containing the table data
        """
        try:
            if not self.connection:
                self.connect()
            
            df = pd.read_sql(f"SELECT * FROM {table_name}", self.connection)
            logger.info(f"Loaded {len(df)} rows from table '{table_name}'")
            return df
        except Exception as e:
            logger.error(f"Error loading data from database: {e}")
            raise
    
    def execute_query(self, query: str) -> pd.DataFrame:
        """
        Execute a SQL query and return results as DataFrame.
        
        Args:
            query: SQL query string
            
        Returns:
            DataFrame containing query results
        """
        try:
            if not self.connection:
                self.connect()
            
            return pd.read_sql(query, self.connection)
        except Exception as e:
            logger.error(f"Error executing query: {e}")
            raise
    
    def __enter__(self):
        """Context manager entry."""
        self.connect()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.close()
