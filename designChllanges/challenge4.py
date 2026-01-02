
class MenuItem:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __repr__(self):
        return f"{self.name} (${self.price})"

class Course:
    def __init__(self, category_name):
        self.category_name = category_name
        self.items = []

    def add_item(self, item):
        self.items.append(item)

class Menu:
    def __init__(self, name):
        self.name = name
        self.courses = []

    def add_course(self, course):
        self.courses.append(course)

    def get_total_item_count(self):
        count = 0
        for course in self.courses:
            count += len(course.items)
        return count

    def get_items_by_course(self, category_name):
        for course in self.courses:
            if course.category_name.lower() == category_name.lower():
                return course.items
        return []

class SpecialMenu(Menu):
    def __init__(self, name):
        super().__init__(name)
        self.discount_rate = 0.30  

    def __repr__(self):
        return f"[SPECIAL - 30% OFF] {self.name}"


class Restaurant:
    def __init__(self, name):
        self.name = name
        self.menus = []

    def add_menu(self, menu):
        self.menus.append(menu)

    def get_special_menus(self):
        return [m for m in self.menus if isinstance(m, SpecialMenu)]

starter = Course("Starters")
starter.add_item(MenuItem("Soup", 10.0))
starter.add_item(MenuItem("Salad", 8.0))

main = Course("Main Course")
main.add_item(MenuItem("Steak", 25.0))

# Create Menus
regular_menu = Menu("Standard Dinner")
regular_menu.add_course(starter)
regular_menu.add_course(main)

special_menu = SpecialMenu("Valentine's Special")
special_menu.add_course(starter)
special_menu.add_course(main)

# Manage Restaurant
rest = Restaurant("The Python Bistro")
rest.add_menu(regular_menu)
rest.add_menu(special_menu)


print(f"Total Items in {regular_menu.name}: {regular_menu.get_total_item_count()}")

print(f"Starters in {regular_menu.name}: {regular_menu.get_items_by_course('Starters')}")

print(f"Special Offer Menus: {rest.get_special_menus()}")
