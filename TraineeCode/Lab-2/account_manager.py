class AccountManager:
    """
    Method to store account details into the account object passed
    """
    def fill_account_data(self, acc):
        acc.acc_no = "123555"
        acc.name = "John Doe"
        acc.balance = 1000.0

        # in account_manager.py, this method contains only pass. 
        # It does absolutely nothing. 
        # The account details (acc_no, name) remain None.
        # TypeError

    """
    Method to display account details from the account object passed
    """
    def display_account_data(self, acc):
        print()
        print("AccNo : " + acc.acc_no)
        print("Name : " + acc.name)
        print("Balance : " + str(acc.balance))
