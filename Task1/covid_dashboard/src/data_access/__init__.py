"""
Data access layer for loading and managing COVID-19 data.
"""

from .loader import DataLoader
from .db_manager import DatabaseManager

__all__ = ["DataLoader", "DatabaseManager"]
