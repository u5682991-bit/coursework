"""
Command-line interface for the COVID-19 Dashboard.
"""

import argparse
import logging
from typing import Optional

logger = logging.getLogger(__name__)


class CommandLineInterface:
    """Handles command-line interface operations."""
    
    def __init__(self):
        """Initialize the CLI."""
        self.parser = self._create_parser()
    
    def _create_parser(self) -> argparse.ArgumentParser:
        """
        Create argument parser.
        
        Returns:
            Configured ArgumentParser
        """
        parser = argparse.ArgumentParser(
            description="COVID-19 Dashboard - Data Analysis and Visualization Tool",
            formatter_class=argparse.RawDescriptionHelpFormatter
        )
        
        # Subcommands
        subparsers = parser.add_subparsers(dest="command", help="Available commands")
        
        # Load command
        load_parser = subparsers.add_parser("load", help="Load COVID-19 data")
        load_parser.add_argument("--source", type=str, default="csv",
                               help="Data source (csv or db)")
        
        # Analyze command
        analyze_parser = subparsers.add_parser("analyze", help="Analyze data")
        analyze_parser.add_argument("--country", type=str, nargs="+",
                                  help="Countries to analyze")
        analyze_parser.add_argument("--metric", type=str,
                                  help="Metric to analyze")
        
        # Visualize command
        viz_parser = subparsers.add_parser("visualize", help="Create visualizations")
        viz_parser.add_argument("--type", type=str, choices=["line", "bar", "map"],
                              help="Chart type")
        viz_parser.add_argument("--country", type=str, nargs="+",
                              help="Countries to visualize")
        
        # Export command
        export_parser = subparsers.add_parser("export", help="Export data")
        export_parser.add_argument("--format", type=str, choices=["csv", "json", "excel"],
                                 default="csv", help="Export format")
        export_parser.add_argument("--output", type=str,
                                 help="Output file path")
        
        # Common arguments
        parser.add_argument("--verbose", "-v", action="store_true",
                          help="Enable verbose output")
        
        return parser
    
    def parse_args(self, args: Optional[list] = None):
        """
        Parse command-line arguments.
        
        Args:
            args: List of arguments (defaults to sys.argv)
            
        Returns:
            Parsed arguments
        """
        return self.parser.parse_args(args)
    
    def display_welcome(self):
        """Display welcome message."""
        print("\n" + "="*60)
        print("  COVID-19 Dashboard - Data Analysis & Visualization Tool")
        print("="*60 + "\n")
    
    def display_menu(self):
        """Display interactive menu."""
        menu = """
        Main Menu:
        1. Load Data
        2. View Statistics
        3. Filter Data
        4. Create Visualizations
        5. Export Data
        6. Exit
        
        Enter your choice (1-6): """
        
        return input(menu).strip()
    
    def get_user_input(self, prompt: str, input_type: type = str):
        """
        Get user input with type conversion.
        
        Args:
            prompt: Input prompt
            input_type: Expected type (str, int, float)
            
        Returns:
            User input converted to specified type
        """
        while True:
            try:
                user_input = input(prompt).strip()
                if input_type == str:
                    return user_input
                return input_type(user_input)
            except ValueError:
                print(f"Invalid input. Please enter a {input_type.__name__}.")
    
    def display_message(self, message: str, level: str = "info"):
        """
        Display a message to the user.
        
        Args:
            message: Message to display
            level: Message level ('info', 'warning', 'error', 'success')
        """
        prefix = {
            "info": "ℹ️ ",
            "warning": "⚠️ ",
            "error": "❌ ",
            "success": "✅ "
        }.get(level, "")
        
        print(f"{prefix}{message}")
    
    def display_error(self, error: Exception):
        """
        Display an error message.
        
        Args:
            error: Exception object
        """
        self.display_message(f"Error: {str(error)}", level="error")
        logger.error(f"Error: {str(error)}", exc_info=True)
    
    def confirm_action(self, prompt: str) -> bool:
        """
        Ask user to confirm an action.
        
        Args:
            prompt: Confirmation prompt
            
        Returns:
            True if user confirms, False otherwise
        """
        response = input(f"{prompt} (y/n): ").strip().lower()
        return response in ["y", "yes"]
