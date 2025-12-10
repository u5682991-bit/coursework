"""
Main entry point for COVID-19 Dashboard CLI application.
"""

import logging
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from src.config import LOG_FILE, LOG_FORMAT, LOG_LEVEL, COVID_DATA_FILE, DB_PATH
from src.data_access.loader import DataLoader
from src.data_access.db_manager import DatabaseManager
from src.processing.cleaning import DataCleaner
from src.processing.filters import DataFilter
from src.processing.summaries import DataSummarizer
from src.presentation.cli import CommandLineInterface
from src.presentation.charts import ChartGenerator
from src.presentation.tables import TableFormatter


# Setup logging
logging.basicConfig(
    level=LOG_LEVEL,
    format=LOG_FORMAT,
    handlers=[
        logging.FileHandler(LOG_FILE),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class CovidDashboard:
    """Main COVID-19 Dashboard application."""
    
    def __init__(self):
        """Initialize the dashboard."""
        self.cli = CommandLineInterface()
        self.data_loader = None
        self.data = None
        logger.info("COVID-19 Dashboard initialized")
    
    def run(self):
        """Run the main application loop."""
        self.cli.display_welcome()
        
        # Parse command-line arguments
        args = self.cli.parse_args()
        
        if args.verbose:
            logger.setLevel(logging.DEBUG)
        
        # Handle commands
        if args.command == "load":
            self.load_data(args.source)
        elif args.command == "analyze":
            self.analyze_data(args)
        elif args.command == "visualize":
            self.create_visualization(args)
        elif args.command == "export":
            self.export_data(args)
        else:
            # Interactive mode
            self.run_interactive()
    
    def run_interactive(self):
        """Run in interactive mode."""
        while True:
            choice = self.cli.display_menu()
            
            if choice == "1":
                self.load_data()
            elif choice == "2":
                self.view_statistics()
            elif choice == "3":
                self.filter_data()
            elif choice == "4":
                self.create_visualization()
            elif choice == "5":
                self.export_data()
            elif choice == "6":
                self.cli.display_message("Thank you for using COVID-19 Dashboard!", "success")
                break
            else:
                self.cli.display_message("Invalid choice. Please try again.", "warning")
    
    def load_data(self, source: str = "csv"):
        """Load COVID-19 data."""
        try:
            self.cli.display_message("Loading COVID-19 data...", "info")
            
            if source == "csv":
                if not COVID_DATA_FILE.exists():
                    self.cli.display_message(
                        f"Data file not found: {COVID_DATA_FILE}",
                        "error"
                    )
                    return
                
                self.data_loader = DataLoader(COVID_DATA_FILE)
                self.data = self.data_loader.load_data()
            elif source == "db":
                with DatabaseManager(DB_PATH) as db:
                    self.data = db.load_dataframe("covid_data")
            
            self.cli.display_message(
                f"Successfully loaded {len(self.data)} rows",
                "success"
            )
            
        except Exception as e:
            self.cli.display_error(e)
    
    def view_statistics(self):
        """View data statistics."""
        if self.data is None:
            self.cli.display_message("Please load data first.", "warning")
            return
        
        try:
            stats = DataSummarizer.get_basic_stats(self.data)
            table = TableFormatter.create_summary_table(self.data)
            TableFormatter.display_table(table, "COVID-19 Data Statistics")
            
        except Exception as e:
            self.cli.display_error(e)
    
    def filter_data(self):
        """Filter data interactively."""
        if self.data is None:
            self.cli.display_message("Please load data first.", "warning")
            return
        
        self.cli.display_message("Filter options coming soon...", "info")
    
    def analyze_data(self, args):
        """Analyze data based on arguments."""
        self.cli.display_message("Analysis functionality coming soon...", "info")
    
    def create_visualization(self, args=None):
        """Create data visualizations."""
        if self.data is None:
            self.cli.display_message("Please load data first.", "warning")
            return
        
        self.cli.display_message("Visualization functionality coming soon...", "info")
    
    def export_data(self, args=None):
        """Export data to file."""
        if self.data is None:
            self.cli.display_message("Please load data first.", "warning")
            return
        
        self.cli.display_message("Export functionality coming soon...", "info")


def main():
    """Main function."""
    try:
        app = CovidDashboard()
        app.run()
    except KeyboardInterrupt:
        print("\n\nApplication interrupted by user.")
        sys.exit(0)
    except Exception as e:
        logger.error(f"Unexpected error: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
