
class Customer:
    def __init__(self, name):
        self.name = name

    def get_discount(self):
        return 0.0

class RegisteredCustomer(Customer):
    def __init__(self, name, membership_id):
        super().__init__(name)
        self.membership_id = membership_id

    def get_discount(self):
        return 0.30 

class Order:
    def __init__(self, customer):
        self.customer = customer
        self.items = []

    def add_item(self, item_price):
        self.items.append(item_price)

    def calculate_final_bill(self):
        total = sum(self.items)
        
        discount_rate = self.customer.get_discount()
        
        final_amount = total - (total * discount_rate)
        return final_amount
    
guest = Customer("Laxman")
reg_user = RegisteredCustomer("Laxman VIP", "MEM999")

order1 = Order(guest)
order1.add_item(100)
print(order1.calculate_final_bill())

order2 = Order(reg_user)
order2.add_item(100)
print(order2.calculate_final_bill()) 