from salary_calculator import SalaryCalculator

class Employee:
    """
    Parameterized Constructor
    """
    def __init__(self, emp_id, name, basic, hra, allowance_percentage, role):
        self.emp_id = emp_id
        self.name = name
        self.basic = basic
        self.hra = hra
        self.allowance_percentage = allowance_percentage
        self.role = role

    """
    Method to get the salary by delegating to SalaryCalculator
    """
    def get_salary(self):
        # Pass 'self' (the current object) to the static calculator method
        return SalaryCalculator.get_salary(self)

    """
    Method to get the allowance by delegating to SalaryCalculator
    """
    def get_allowance(self):
        return SalaryCalculator.get_allowance(self)