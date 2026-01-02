from employee_report import EmployeeReport
from role_builder import RoleBuilder
from roles import Roles
from employee import Employee
import sys

class Program:
    @staticmethod
    def main(args):
        # Create a list (array) of size 4 initialized with None
        employees = [None] * 4

        print("Enter employee information")

        for i in range(len(employees)):
            print("\nEmployee No : " + str(i+1))
            
            emp = Employee()

            print("Id : ", end="")
            emp.emp_id = input()

            print("Name : ", end="")
            emp.name = input()

            print("Basic : ", end="")

            emp.basic = float(input())

            print("HRA : ", end="")
            emp.hra = float(input())

            print("Percentage of Allowance : ", end="")
            emp.allowance_percentage = float(input())

            print("Enter Role Id : ")
            # Display valid roles using constants and helper
            print(str(Roles.DEVELOPER) + ". " + RoleBuilder.get_role_description(Roles.DEVELOPER))
            print(str(Roles.TEST_ENGINEER) + ". " + RoleBuilder.get_role_description(Roles.TEST_ENGINEER))
            print(str(Roles.SR_DEVELOPER) + ". " + RoleBuilder.get_role_description(Roles.SR_DEVELOPER))
            print(str(Roles.DESIGNER) + ". " + RoleBuilder.get_role_description(Roles.DESIGNER))
            
            print("Select : ", end="")
            emp.role = int(input())
            employees[i] = emp

        # Report Date Input
        print("\nEnter the date of the report (dd/mm/yyyy) : ", end="")
        date_input = input()

        # Create Report Object
        report = EmployeeReport()
        
        # Set the date property
        report.report_date = date_input

        # Generate the report
        report.display_employees(employees)

        input("\nPress Enter to exit...")

if __name__ == "__main__":
    Program.main(sys.argv[1:])