"""
Streamlit web application entry point for COVID-19 Dashboard.

Run with: streamlit run app_streamlit.py
"""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from src.ui.web_streamlit import StreamlitApp


def main():
    """Main function to run Streamlit app."""
    app = StreamlitApp()
    app.run()


if __name__ == "__main__":
    main()
