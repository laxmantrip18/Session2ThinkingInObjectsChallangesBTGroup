# ---------------------------------------------------------
# 1. Base Entities
# ---------------------------------------------------------
class Customer:
    def __init__(self, name, id_proof):
        self.name = name
        self.id_proof = id_proof

    def __repr__(self):
        return f"{self.name} ({self.id_proof})"

# The Abstract Base Class
class Ship:
    def __init__(self, name):
        self.name = name

    def calculate_revenue(self):
        return 0.0

# ---------------------------------------------------------
# 2. Specialized Ships (Polymorphism)
# ---------------------------------------------------------
class CruiseShip(Ship):
    def __init__(self, name, ticket_price):
        super().__init__(name)
        self.ticket_price = ticket_price
        self.passengers = [] # List of Customer Objects

    def register_customer(self, customer):
        self.passengers.append(customer)

    # Specific Math: Ticket * Count
    def calculate_revenue(self):
        return len(self.passengers) * self.ticket_price

    # Requirement 3: List all customer details for a cruise ship
    def get_passenger_manifest(self):
        return self.passengers

class CargoShip(Ship):
    def __init__(self, name, rate_per_ton):
        super().__init__(name)
        self.rate_per_ton = rate_per_ton
        self.cargo_manifest = [] # Stores tuples: (Customer, Weight)

    def register_customer(self, customer, weight_in_tons):
        # For cargo, we need to know HOW MUCH they are sending
        self.cargo_manifest.append({
            "customer": customer,
            "weight": weight_in_tons
        })

    # Specific Math: Sum of (Weight * Rate)
    def calculate_revenue(self):
        total_revenue = 0
        for entry in self.cargo_manifest:
            total_revenue += entry["weight"] * self.rate_per_ton
        return total_revenue

# ---------------------------------------------------------
# 3. The Manager (Marine Company)
# ---------------------------------------------------------
class MarineCompany:
    def __init__(self):
        self.fleet = []

    def add_ship(self, ship):
        self.fleet.append(ship)

    # Requirement 1: Total amount collected (Global)
    def get_total_company_revenue(self):
        total = 0
        for ship in self.fleet:
            total += ship.calculate_revenue()
        return total

    # Requirement 2: List total amount for every ship
    def print_ship_revenue_report(self):
        print("\n--- Fleet Revenue Report ---")
        for ship in self.fleet:
            print(f"Ship: {ship.name} | Revenue: ${ship.calculate_revenue()}")

# ---------------------------------------------------------
# 4. Usage Scenario
# ---------------------------------------------------------
# Create Company
company = MarineCompany()

# Create Ships
titanic = CruiseShip("Titanic II", 100.0) # $100 per ticket
evergreen = CargoShip("Evergreen", 50.0)  # $50 per ton

company.add_ship(titanic)
company.add_ship(evergreen)

# Create Customers
c1 = Customer("Laxman", "PASS123")
c2 = Customer("John", "PASS456")
c3 = Customer("Amazon Inc", "CORP999")

# Register Activities
titanic.register_customer(c1)
titanic.register_customer(c2)

# Amazon sends 1000 tons of cargo
evergreen.register_customer(c3, 1000) 

# --- Testing Requirements ---

# 1. Total Company Revenue
# Titanic: 2 * 100 = 200
# Evergreen: 1000 * 50 = 50,000
# Total: 50,200
print(f"Total Company Revenue: ${company.get_total_company_revenue()}")

# 2. Revenue Per Ship
company.print_ship_revenue_report()

# 3. List Customers for Cruise Ship
print(f"\nPassengers on {titanic.name}: {titanic.get_passenger_manifest()}")