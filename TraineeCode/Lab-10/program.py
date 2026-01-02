from employee_report import EmployeeReport
from role_builder import RoleBuilder
from roles import Roles
from employee import Employee
import sys

class Program:
    @staticmethod
    def main(args):
        employees = [None] * 4

        print("Enter employee information")

        for i in range(len(employees)):
            print("\nEmployee No : " + str(i+1))

            # 1. Collect all inputs into local variables first
            print("Id : ", end="")
            emp_id = input()

            print("Name : ", end="")
            name = input()

            print("Basic : ", end="")
            basic = float(input())

            print("HRA : ", end="")
            hra = float(input())

            print("Percentage of Allowance : ", end="")
            allowance_percentage = float(input())

            print("Enter Role Id : ")
            print(str(Roles.DEVELOPER) + ". " + RoleBuilder.get_role_description(Roles.DEVELOPER))
            print(str(Roles.TEST_ENGINEER) + ". " + RoleBuilder.get_role_description(Roles.TEST_ENGINEER))
            print(str(Roles.SR_DEVELOPER) + ". " + RoleBuilder.get_role_description(Roles.SR_DEVELOPER))
            print(str(Roles.DESIGNER) + ". " + RoleBuilder.get_role_description(Roles.DESIGNER))
            
            print("Select : ", end="")
            role = int(input())

            # 2. Create the object using the Parameterized Constructor
            emp = Employee(emp_id, name, basic, hra, allowance_percentage, role)

            # 3. Store in array
            employees[i] = emp

        print("\nEnter the date of the report (dd/mm/yyyy) : ", end="")
        date_input = input()

        report = EmployeeReport()
        report.report_date = date_input
        report.display_employees(employees)

        input("\nPress Enter to exit...")

if __name__ == "__main__":
    Program.main(sys.argv[1:])