"""
Investment Simulator - Main Entry Point

A simple and educational GUI application to simulate investment growth
with compound interest and monthly contributions.

Author: Investment Simulator Team
Date: 2025
"""

import tkinter as tk
from gui import InvestmentSimulatorGUI

def main():
    """Main function to run the application."""
    root = tk.Tk()
    app = InvestmentSimulatorGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()