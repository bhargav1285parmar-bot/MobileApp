"""Streamlit entry point for the SMARTY COMMERCE web interface."""

import config
from ui.streamlit_page import SmartyStreamlitApp


def main() -> None:
    """Initialize required directories and render the Streamlit dashboard."""
    config.ensure_directories()
    app = SmartyStreamlitApp()
    app.run()


if __name__ == "__main__":
    main()
