"""
Graph visualization module using matplotlib.
Creates a visual representation of investment growth over time.
"""

import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import tkinter as tk

class InvestmentGraph:
    """Generate and display investment growth graph."""
    
    @staticmethod
    def show_graph(monthly_data, currency_symbol='EUR'):
        """
        Display investment growth graph in a new window.
        
        Args:
            monthly_data (list): List of tuples (month, balance)
            currency_symbol (str): Currency symbol to display
        """
        # Create new window
        graph_window = tk.Toplevel()
        graph_window.title("Investment Growth Chart")
        graph_window.geometry("800x600")
        
        # Extract months and balances
        months = [data[0] for data in monthly_data]
        balances = [data[1] for data in monthly_data]
        
        # Create figure
        fig, ax = plt.subplots(figsize=(10, 6))
        
        # Plot data
        ax.plot(months, balances, linewidth=2, color='#2E86AB', marker='o', 
                markersize=3, markevery=max(1, len(months)//20))
        
        # Styling
        ax.set_xlabel('Months', fontsize=12, fontweight='bold')
        ax.set_ylabel(f'Balance ({currency_symbol})', fontsize=12, fontweight='bold')
        ax.set_title('Investment Growth Over Time', fontsize=14, fontweight='bold', pad=20)
        
        # Grid
        ax.grid(True, alpha=0.3, linestyle='--')
        
        # Format y-axis with currency
        ax.yaxis.set_major_formatter(plt.FuncFormatter(
            lambda x, p: f'{currency_symbol}{x:,.0f}'
        ))
        
        # Background color
        ax.set_facecolor('#F8F9FA')
        fig.patch.set_facecolor('white')
        
        # Tight layout
        plt.tight_layout()
        
        # Embed in tkinter window
        canvas = FigureCanvasTkAgg(fig, master=graph_window)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        # Close button
        close_btn = tk.Button(graph_window, text="Close", command=graph_window.destroy,
                             bg='#DC3545', fg='white', font=('Arial', 10, 'bold'),
                             padx=20, pady=5)
        close_btn.pack(pady=10)