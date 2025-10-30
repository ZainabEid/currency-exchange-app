"""
Currency Exchange Application
Main entry point for the application.
"""

import tkinter as tk
from ui.main_window import MainWindow


def main():
    """Initialize and run the application."""
    root = tk.Tk()
    app = MainWindow(root)
    root.mainloop()


if __name__ == "__main__":
    main()

