from employee import Employee
from address import Address

class Program:
    @staticmethod
    def main(args):
        # Create an empty Employee object
        emp = Employee()
        
        # Pass the object to be filled with data
        Program.store_data(emp)
        
        # Pass the filled object to be displayed
        Program.show_data(emp)

    @staticmethod
    def store_data(emp):
        emp.emp_id = "E1001"
        emp.name = "Laxman Tripathi"
        emp.gender = "Male"

        # Create the Address object separately
        addr_obj = Address("123 Tech Park", "Indiranagar", "Bengaluru", "560038")

        # This assigns the entire 'addr_obj' to the 'address' attribute of 'emp'
        emp.address = addr_obj

    @staticmethod
    def show_data(emp):
        print("Employee Id : " + str(emp.emp_id))
        print("Employee Name : " + str(emp.name))
        print("Employee Gender : " + str(emp.gender))

        print("Employee Address : --------------")
        
        
        if emp.address is not None:
            print("Address 1 : " + emp.address.address1)
            print("Address 2 : " + emp.address.address2)
            print("City : " + emp.address.city)
            print("PinCode : " + str(emp.address.pincode))
        print("----------------------------------")


if __name__ == "__main__":
    Program.main([])