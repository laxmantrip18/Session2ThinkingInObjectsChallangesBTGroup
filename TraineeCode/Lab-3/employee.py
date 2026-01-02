"""
Class to represent employee information
"""
class Employee:
    # Constructor to initialize employee fields
    def __init__(self):
        self.emp_id = None
        self.name = None
        self.gender = None
        
        # This is where the Composition happens. 
        # This variable is intended to hold an 'Address' object later.
        self.address = None