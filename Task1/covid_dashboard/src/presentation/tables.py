"""
Table formatting utilities for displaying COVID-19 data.
"""

import pandas as pd
import logging
from typing import Optional, List
from tabulate import tabulate

logger = logging.getLogger(__name__)


class TableFormatter:
    """Formats and displays data in table format."""
    
    @staticmethod
    def format_dataframe(df: pd.DataFrame,
                        max_rows: Optional[int] = 20,
                        max_cols: Optional[int] = None,
                        precision: int = 2) -> str:
        """
        Format DataFrame as a string table.
        
        Args:
            df: Input DataFrame
            max_rows: Maximum number of rows to display
            max_cols: Maximum number of columns to display
            precision: Decimal precision for floats
            
        Returns:
            Formatted table string
        """
        # Set pandas display options temporarily
        with pd.option_context('display.max_rows', max_rows,
                             'display.max_columns', max_cols,
                             'display.precision', precision):
            return str(df)
    
    @staticmethod
    def create_summary_table(df: pd.DataFrame,
                           columns: Optional[List[str]] = None) -> str:
        """
        Create a summary statistics table.
        
        Args:
            df: Input DataFrame
            columns: Specific columns to include
            
        Returns:
            Formatted summary table
        """
        if columns:
            df = df[columns]
        
        summary = df.describe()
        table = tabulate(summary, headers='keys', tablefmt='grid', floatfmt='.2f')
        logger.info("Created summary table")
        return table
    
    @staticmethod
    def create_comparison_table(df: pd.DataFrame,
                              group_by: str,
                              metrics: List[str],
                              agg_func: str = 'sum') -> str:
        """
        Create a comparison table grouped by a column.
        
        Args:
            df: Input DataFrame
            group_by: Column to group by
            metrics: Metrics to include
            agg_func: Aggregation function
            
        Returns:
            Formatted comparison table
        """
        agg_dict = {metric: agg_func for metric in metrics}
        grouped = df.groupby(group_by).agg(agg_dict).reset_index()
        table = tabulate(grouped, headers='keys', tablefmt='grid',
                       showindex=False, floatfmt='.2f')
        logger.info(f"Created comparison table grouped by {group_by}")
        return table
    
    @staticmethod
    def create_pivot_table(df: pd.DataFrame,
                         index: str,
                         columns: str,
                         values: str,
                         aggfunc: str = 'sum') -> str:
        """
        Create a pivot table.
        
        Args:
            df: Input DataFrame
            index: Column for row index
            columns: Column for column headers
            values: Column for values
            aggfunc: Aggregation function
            
        Returns:
            Formatted pivot table
        """
        pivot = pd.pivot_table(df, index=index, columns=columns,
                             values=values, aggfunc=aggfunc)
        table = tabulate(pivot, headers='keys', tablefmt='grid', floatfmt='.2f')
        logger.info("Created pivot table")
        return table
    
    @staticmethod
    def display_table(table: str, title: Optional[str] = None):
        """
        Display a table with optional title.
        
        Args:
            table: Formatted table string
            title: Optional title
        """
        if title:
            print(f"\n{'='*60}")
            print(f"  {title}")
            print('='*60)
        print(table)
        print()
    
    @staticmethod
    def export_to_csv(df: pd.DataFrame, filepath: str):
        """
        Export DataFrame to CSV file.
        
        Args:
            df: DataFrame to export
            filepath: Output file path
        """
        try:
            df.to_csv(filepath, index=False)
            logger.info(f"Exported table to {filepath}")
        except Exception as e:
            logger.error(f"Error exporting table: {e}")
            raise
    
    @staticmethod
    def export_to_excel(df: pd.DataFrame, filepath: str, sheet_name: str = "Data"):
        """
        Export DataFrame to Excel file.
        
        Args:
            df: DataFrame to export
            filepath: Output file path
            sheet_name: Name of the Excel sheet
        """
        try:
            df.to_excel(filepath, sheet_name=sheet_name, index=False)
            logger.info(f"Exported table to {filepath}")
        except Exception as e:
            logger.error(f"Error exporting table: {e}")
            raise
