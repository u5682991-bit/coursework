"""
CSV data loader for COVID-19 dataset.
"""

import pandas as pd
import logging
from pathlib import Path
from typing import Optional

logger = logging.getLogger(__name__)


class DataLoader:
    """Load and cache COVID-19 data from CSV."""
    
    def __init__(self, file_path: Path):
        # store file path and initialize data cache
        self.file_path = file_path
        self._data: Optional[pd.DataFrame] = None
    
    def load_data(self) -> pd.DataFrame:
        # load data from CSV and cache it
        try:
            logger.info(f"Loading data from {self.file_path}")
            self._data = pd.read_csv(self.file_path)
            logger.info(f"Loaded {len(self._data)} rows")
            return self._data
        except FileNotFoundError:
            logger.error(f"File not found: {self.file_path}")
            raise
        except Exception as e:
            logger.error(f"Error loading data: {e}")
            raise
    
    @property
    def data(self) -> pd.DataFrame:
        # lazy load: load from file on first access, return cache afterwards
        if self._data is None:
            self.load_data()
        return self._data
    
    def get_columns(self) -> list:
        # return list of column names
        return list(self.data.columns)
    
    def get_shape(self) -> tuple:
        # return number of rows and columns
        return self.data.shape
