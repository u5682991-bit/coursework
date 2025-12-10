"""
Chart generation utilities using Plotly for COVID-19 data visualization.
"""

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import logging
from pathlib import Path
from typing import Optional, List

logger = logging.getLogger(__name__)


class ChartGenerator:
    """Generates various types of charts for COVID-19 data."""
    
    def __init__(self, output_dir: Optional[Path] = None):
        """
        Initialize the ChartGenerator.
        
        Args:
            output_dir: Directory to save charts
        """
        self.output_dir = output_dir
    
    def create_line_chart(self, df: pd.DataFrame,
                         x: str, y: str,
                         color: Optional[str] = None,
                         title: str = "Line Chart",
                         **kwargs) -> go.Figure:
        """
        Create a line chart.
        
        Args:
            df: Input DataFrame
            x: Column name for x-axis
            y: Column name for y-axis
            color: Column name for color grouping
            title: Chart title
            **kwargs: Additional Plotly arguments
            
        Returns:
            Plotly Figure object
        """
        try:
            fig = px.line(df, x=x, y=y, color=color, title=title, **kwargs)
            fig.update_layout(hovermode="x unified")
            logger.info(f"Created line chart: {title}")
            return fig
        except Exception as e:
            logger.error(f"Error creating line chart: {e}")
            raise
    
    def create_bar_chart(self, df: pd.DataFrame,
                        x: str, y: str,
                        color: Optional[str] = None,
                        title: str = "Bar Chart",
                        orientation: str = "v",
                        **kwargs) -> go.Figure:
        """
        Create a bar chart.
        
        Args:
            df: Input DataFrame
            x: Column name for x-axis
            y: Column name for y-axis
            color: Column name for color grouping
            title: Chart title
            orientation: Bar orientation ('v' or 'h')
            **kwargs: Additional Plotly arguments
            
        Returns:
            Plotly Figure object
        """
        try:
            fig = px.bar(df, x=x, y=y, color=color, title=title,
                        orientation=orientation, **kwargs)
            logger.info(f"Created bar chart: {title}")
            return fig
        except Exception as e:
            logger.error(f"Error creating bar chart: {e}")
            raise
    
    def create_scatter_plot(self, df: pd.DataFrame,
                          x: str, y: str,
                          color: Optional[str] = None,
                          size: Optional[str] = None,
                          title: str = "Scatter Plot",
                          **kwargs) -> go.Figure:
        """
        Create a scatter plot.
        
        Args:
            df: Input DataFrame
            x: Column name for x-axis
            y: Column name for y-axis
            color: Column name for color grouping
            size: Column name for bubble size
            title: Chart title
            **kwargs: Additional Plotly arguments
            
        Returns:
            Plotly Figure object
        """
        try:
            fig = px.scatter(df, x=x, y=y, color=color, size=size,
                           title=title, **kwargs)
            logger.info(f"Created scatter plot: {title}")
            return fig
        except Exception as e:
            logger.error(f"Error creating scatter plot: {e}")
            raise
    
    def create_map(self, df: pd.DataFrame,
                  location: str,
                  color: str,
                  hover_data: Optional[List[str]] = None,
                  title: str = "Map Visualization",
                  **kwargs) -> go.Figure:
        """
        Create a choropleth map.
        
        Args:
            df: Input DataFrame
            location: Column name for location codes
            color: Column name for color values
            hover_data: List of columns to show on hover
            title: Chart title
            **kwargs: Additional Plotly arguments
            
        Returns:
            Plotly Figure object
        """
        try:
            fig = px.choropleth(df, locations=location, color=color,
                              hover_data=hover_data, title=title,
                              locationmode="country names", **kwargs)
            logger.info(f"Created map: {title}")
            return fig
        except Exception as e:
            logger.error(f"Error creating map: {e}")
            raise
    
    def create_heatmap(self, df: pd.DataFrame,
                      x: str, y: str, z: str,
                      title: str = "Heatmap",
                      **kwargs) -> go.Figure:
        """
        Create a heatmap.
        
        Args:
            df: Input DataFrame
            x: Column name for x-axis
            y: Column name for y-axis
            z: Column name for values
            title: Chart title
            **kwargs: Additional Plotly arguments
            
        Returns:
            Plotly Figure object
        """
        try:
            pivot_df = df.pivot(index=y, columns=x, values=z)
            fig = go.Figure(data=go.Heatmap(
                z=pivot_df.values,
                x=pivot_df.columns,
                y=pivot_df.index,
                colorscale="Viridis"
            ))
            fig.update_layout(title=title)
            logger.info(f"Created heatmap: {title}")
            return fig
        except Exception as e:
            logger.error(f"Error creating heatmap: {e}")
            raise
    
    def save_chart(self, fig: go.Figure, filename: str,
                  format: str = "html"):
        """
        Save chart to file.
        
        Args:
            fig: Plotly Figure object
            filename: Output filename
            format: Output format ('html', 'png', 'jpg', 'svg')
        """
        try:
            if self.output_dir:
                output_path = self.output_dir / filename
            else:
                output_path = Path(filename)
            
            if format == "html":
                fig.write_html(str(output_path))
            else:
                fig.write_image(str(output_path))
            
            logger.info(f"Saved chart to {output_path}")
        except Exception as e:
            logger.error(f"Error saving chart: {e}")
            raise
    
    def show_chart(self, fig: go.Figure):
        """
        Display chart in browser.
        
        Args:
            fig: Plotly Figure object
        """
        fig.show()
