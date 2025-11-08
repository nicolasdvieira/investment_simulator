"""
Financial calculation module for investment simulation.
Handles compound interest calculations with monthly contributions.
"""

class InvestmentCalculator:
    """Calculate investment growth with compound interest and monthly contributions."""
    
    @staticmethod
    def calculate(initial_investment, monthly_contribution, annual_rate, years):
        """
        Calculate final balance, total invested, and interest earned.
        
        Args:
            initial_investment (float): Initial amount invested
            monthly_contribution (float): Monthly deposit amount
            annual_rate (float): Annual interest rate (percentage)
            years (int): Investment period in years
            
        Returns:
            dict: Dictionary containing total_invested, interest_earned, final_balance
        """
        # Convert annual rate to monthly decimal
        monthly_rate = annual_rate / 12 / 100
        
        # Total number of months
        total_months = years * 12
        
        # Calculate future value of initial investment
        fv_initial = initial_investment * ((1 + monthly_rate) ** total_months)
        
        # Calculate future value of monthly contributions
        if monthly_rate > 0:
            fv_contributions = monthly_contribution * (((1 + monthly_rate) ** total_months - 1) / monthly_rate)
        else:
            fv_contributions = monthly_contribution * total_months
        
        # Final balance
        final_balance = fv_initial + fv_contributions
        
        # Total invested
        total_invested = initial_investment + (monthly_contribution * total_months)
        
        # Interest earned
        interest_earned = final_balance - total_invested
        
        # ROI (Return on Investment)
        roi_percentage = (interest_earned / total_invested) * 100 if total_invested > 0 else 0
        
        return {
            'total_invested': total_invested,
            'interest_earned': interest_earned,
            'final_balance': final_balance,
            'roi_percentage': roi_percentage
        }
    
    @staticmethod
    def calculate_monthly_growth(initial_investment, monthly_contribution, annual_rate, years):
        """
        Calculate month-by-month balance for graphing.
        
        Returns:
            list: List of tuples (month, balance)
        """
        monthly_rate = annual_rate / 12 / 100
        total_months = years * 12
        
        balances = []
        balance = initial_investment
        
        for month in range(total_months + 1):
            balances.append((month, balance))
            
            if month < total_months:
                # Add interest
                balance = balance * (1 + monthly_rate)
                # Add monthly contribution
                balance += monthly_contribution
        
        return balances