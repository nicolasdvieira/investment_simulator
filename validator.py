"""
Input validation module.
Ensures all user inputs are valid before processing.
"""

class InputValidator:
    """Validate user input fields for the investment simulator."""
    
    @staticmethod
    def validate(initial_investment, monthly_contribution, annual_rate, years):
        """
        Validate all input fields.
        
        Args:
            initial_investment (str): Initial investment value
            monthly_contribution (str): Monthly contribution value
            annual_rate (str): Annual interest rate value
            years (str): Investment period value
            
        Returns:
            tuple: (is_valid, error_message, converted_values)
        """
        try:
            # Check if any field is empty
            if not all([initial_investment, monthly_contribution, annual_rate, years]):
                return False, "Error: All fields are required.", None
            
            # Convert to appropriate types
            initial = float(initial_investment)
            monthly = float(monthly_contribution)
            rate = float(annual_rate)
            period = int(years)
            
            # Check if values are positive
            if initial < 0 or monthly < 0 or rate < 0 or period <= 0:
                return False, "Error: All values must be positive.", None
            
            # Check reasonable ranges
            if rate > 100:
                return False, "Error: Interest rate seems unrealistic (max 100%).", None
            
            if period > 100:
                return False, "Error: Investment period seems unrealistic (max 100 years).", None
            
            return True, "", {
                'initial_investment': initial,
                'monthly_contribution': monthly,
                'annual_rate': rate,
                'years': period
            }
            
        except ValueError:
            return False, "Error: Please enter valid numeric values.", None