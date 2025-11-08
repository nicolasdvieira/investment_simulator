"""
Graphical User Interface module.
Main application window and user interaction handling.
"""

import tkinter as tk
from tkinter import messagebox
from calculator import InvestmentCalculator
from validator import InputValidator
from graph import InvestmentGraph

class InvestmentSimulatorGUI:
    """Main GUI class for Investment Simulator application."""
    
    def __init__(self, root):
        """Initialize the GUI application."""
        self.root = root
        self.root.title("Investment Simulator")
        self.root.geometry("500x650")
        self.root.resizable(False, False)
        self.root.configure(bg='#F0F0F0')
        
        # Currency options
        self.currencies = ['EUR', 'USD', 'GRB']
        self.current_currency = tk.StringVar(value='EUR')
        
        # Store monthly data for graphing
        self.monthly_data = None
        
        self._create_widgets()
    
    def _create_widgets(self):
        """Create all GUI widgets."""
        # Title
        title_label = tk.Label(self.root, text="?? Investment Simulator",
                              font=('Arial', 20, 'bold'), bg='#F0F0F0', fg='#2C3E50')
        title_label.pack(pady=20)
        
        # Main frame
        main_frame = tk.Frame(self.root, bg='white', padx=30, pady=20)
        main_frame.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)
        
        # Currency selector
        currency_frame = tk.Frame(main_frame, bg='white')
        currency_frame.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        tk.Label(currency_frame, text="Currency:", font=('Arial', 10),
                bg='white', fg='#34495E').pack(side=tk.LEFT, padx=5)
        
        currency_menu = tk.OptionMenu(currency_frame, self.current_currency, *self.currencies)
        currency_menu.config(font=('Arial', 10), bg='#ECF0F1', width=5)
        currency_menu.pack(side=tk.LEFT)
        
        # Input fields
        self._create_input_field(main_frame, "?? Initial Investment:", 1)
        self._create_input_field(main_frame, "?? Monthly Contribution:", 2)
        self._create_input_field(main_frame, "?? Annual Interest Rate (%):", 3)
        self._create_input_field(main_frame, "?? Investment Period (years):", 4)
        
        # Buttons frame
        button_frame = tk.Frame(main_frame, bg='white')
        button_frame.grid(row=5, column=0, columnspan=2, pady=20)
        
        # Simulate button
        simulate_btn = tk.Button(button_frame, text="Simulate", command=self._simulate,
                                bg='#27AE60', fg='white', font=('Arial', 12, 'bold'),
                                padx=30, pady=8, cursor='hand2')
        simulate_btn.pack(side=tk.LEFT, padx=5)
        
        # Clear button
        clear_btn = tk.Button(button_frame, text="Clear", command=self._clear_fields,
                             bg='#95A5A6', fg='white', font=('Arial', 12, 'bold'),
                             padx=30, pady=8, cursor='hand2')
        clear_btn.pack(side=tk.LEFT, padx=5)
        
        # Graph button
        self.graph_btn = tk.Button(button_frame, text="Show Graph", command=self._show_graph,
                                   bg='#3498DB', fg='white', font=('Arial', 12, 'bold'),
                                   padx=20, pady=8, cursor='hand2', state=tk.DISABLED)
        self.graph_btn.pack(side=tk.LEFT, padx=5)
        
        # Results frame
        results_frame = tk.Frame(main_frame, bg='#ECF0F1', relief=tk.RIDGE, borderwidth=2)
        results_frame.grid(row=6, column=0, columnspan=2, pady=10, sticky='ew')
        
        self.results_label = tk.Label(results_frame, text="Results will appear here...",
                                      font=('Courier', 11), bg='#ECF0F1', fg='#2C3E50',
                                      justify=tk.LEFT, padx=15, pady=15)
        self.results_label.pack()
        
        # Footer
        footer_label = tk.Label(main_frame, text="Simulate your financial growth easily.",
                               font=('Arial', 9, 'italic'), bg='white', fg='#7F8C8D')
        footer_label.grid(row=7, column=0, columnspan=2, pady=(10, 0))
    
    def _create_input_field(self, parent, label_text, row):
        """Create a labeled input field."""
        label = tk.Label(parent, text=label_text, font=('Arial', 11),
                        bg='white', fg='#34495E', anchor='w')
        label.grid(row=row, column=0, sticky='w', pady=8)
        
        entry = tk.Entry(parent, font=('Arial', 11), width=20, relief=tk.SOLID, borderwidth=1)
        entry.grid(row=row, column=1, sticky='ew', pady=8, padx=(10, 0))
        
        # Store entry references
        if not hasattr(self, 'entries'):
            self.entries = {}
        
        field_name = label_text.split()[1].lower()
        self.entries[field_name] = entry
    
    def _simulate(self):
        """Handle simulate button click."""
        # Get input values
        initial = self.entries['initial'].get()
        monthly = self.entries['monthly'].get()
        rate = self.entries['annual'].get()
        years = self.entries['investment'].get()
        
        # Validate inputs
        is_valid, error_msg, values = InputValidator.validate(initial, monthly, rate, years)
        
        if not is_valid:
            messagebox.showerror("Validation Error", error_msg)
            return
        
        # Calculate results
        results = InvestmentCalculator.calculate(
            values['initial_investment'],
            values['monthly_contribution'],
            values['annual_rate'],
            values['years']
        )
        
        # Calculate monthly data for graph
        self.monthly_data = InvestmentCalculator.calculate_monthly_growth(
            values['initial_investment'],
            values['monthly_contribution'],
            values['annual_rate'],
            values['years']
        )
        
        # Display results
        self._display_results(results)
        
        # Enable graph button
        self.graph_btn.config(state=tk.NORMAL)
    
    def _display_results(self, results):
        """Display calculation results."""
        currency = self.current_currency.get()
        
        result_text = f"""
Total Invested:      {currency}{results['total_invested']:,.2f}
Interest Earned:     {currency}{results['interest_earned']:,.2f}
Final Balance:       {currency}{results['final_balance']:,.2f}

ROI:                 +{results['roi_percentage']:.2f}%
        """
        
        self.results_label.config(text=result_text.strip(), fg='#27AE60', font=('Courier', 11, 'bold'))
    
    def _clear_fields(self):
        """Clear all input fields and results."""
        for entry in self.entries.values():
            entry.delete(0, tk.END)
        
        self.results_label.config(text="Results will appear here...", 
                                 fg='#2C3E50', font=('Courier', 11))
        self.graph_btn.config(state=tk.DISABLED)
        self.monthly_data = None
    
    def _show_graph(self):
        """Display investment growth graph."""
        if self.monthly_data:
            InvestmentGraph.show_graph(self.monthly_data, self.current_currency.get())
        else:
            messagebox.showwarning("No Data", "Please run a simulation first.")