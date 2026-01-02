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
            print(str(Roles.DEVELOPER.value) + ". " + RoleBuilder.get_role_description(Roles.DEVELOPER))
            print(str(Roles.TEST_ENGINEER.value) + ". " + RoleBuilder.get_role_description(Roles.TEST_ENGINEER))
            print(str(Roles.SR_DEVELOPER.value) + ". " + RoleBuilder.get_role_description(Roles.SR_DEVELOPER))
            print(str(Roles.DESIGNER.value) + ". " + RoleBuilder.get_role_description(Roles.DESIGNER))
            
            print("Select : ", end="")
            emp.role = int(input())

            employees[i] = emp

        print("\nEnter the date of the report (dd/mm/yyyy) : ", end="")
        dt_report = input()

        report = EmployeeReport(dt_report)
        
        report.display_employees(employees)

        input("\nPress Enter to exit...")

if __name__ == "__main__":
    Program.main(sys.argv[1:])