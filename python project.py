# import datetime

# class Cafe:
#     def __init__(self):
#         self.menu = {}
#         self.orders = {}
#         self.inventory = {}

#     def add_menu_item(self, name, price):
#         self.menu[name] = price

#     def remove_menu_item(self, name):
#         if name in self.menu:
#             del self.menu[name]
#         else:
#             print(f"{name} not found in menu.")

#     def display_menu(self):
#         print("Menu:")
#         for item, price in self.menu.items():
#             print(f"{item}: Rs.{price:.2f}")

#     def place_order(self, customer_name, order_items):
#         order_total = 0
#         for item in order_items:
#             if item in self.menu:
#                 order_total += self.menu[item]
#             else:
#                 print(f"{item} not found in menu.")
#         self.orders[customer_name] = order_items, order_total

#     def display_orders(self):
#         print("Orders:")
#         for customer, (items, total) in self.orders.items():
#             print(f"Customer: {customer}")
#             print("Items:", ", ".join(items))
#             print(f"Total: ${total:.2f}")
#             print()

#     def cancel_order(self, customer_name):
#         if customer_name in self.orders:
#             del self.orders[customer_name]
#         else:
#             print(f"No order found for {customer_name}.")

#     def manage_inventory(self, item, quantity):
#         if item in self.inventory:
#             self.inventory[item] += quantity
#         else:
#             self.inventory[item] = quantity

#     def display_inventory(self):
#         print("Inventory:")
#         for item, quantity in self.inventory.items():
#             print(f"{item}: {quantity}")

# def main():
#     cafe = Cafe()

#     # Add initial menu items
#     cafe.add_menu_item("Hot Coffee", 30)
#     cafe.add_menu_item("Cold Coffee", 60)
#     cafe.add_menu_item("Latte", 90)
#     cafe.add_menu_item("Cappuccino", 120)
#     cafe.add_menu_item("Mocha", 150)
#     cafe.add_menu_item("Espresso", 180)
#     cafe.add_menu_item("Tea", 25)

#     # Initialize inventory
#     cafe.manage_inventory("Coffee Beans", 100)
#     cafe.manage_inventory("Milk", 50)
#     cafe.manage_inventory("Sugar", 200)

#     while True:
#         print("\nCafe Management System")
#         print("1. Display Menu")
#         print("2. Add Menu Item")
#         print("3. Remove Menu Item")
#         print("4. Place Order")
#         print("5. Display Orders")
#         print("6. Cancel Order")
#         print("7. Manage Inventory")
#         print("8. Display Inventory")
#         print("9. Exit")

#         choice = input("Enter your choice: ")

#         if choice == "1":
#             cafe.display_menu()
#         elif choice == "2":
#             name = input("Enter menu item name: ")
#             price = float(input("Enter price: "))
#             cafe.add_menu_item(name, price)
#         elif choice == "3":
#             name = input("Enter menu item name: ")
#             cafe.remove_menu_item(name)
#         elif choice == "4":
#             customer_name = input("Enter customer name: ")
#             order_items = input("Enter order items (comma-separated): ").split(",")
#             cafe.place_order(customer_name, order_items)
#         elif choice == "5":
#             cafe.display_orders()
#         elif choice == "6":
#             customer_name = input("Enter customer name: ")
#             cafe.cancel_order(customer_name)
#         elif choice == "7":
#             item = input("Enter item name: ")
#             quantity = int(input("Enter quantity: "))
#             cafe.manage_inventory(item, quantity)
#         elif choice == "8":
#             cafe.display_inventory()
#         elif choice == "9":
#             break
#         else:
#             print("Invalid choice. Please try again.")

# if __name__ == "__main__":
#     main()