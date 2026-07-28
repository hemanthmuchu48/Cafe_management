menu = {
    "Coffee": 50,
    "Tea": 30,
    "Cappuccino": 80,
    "Latte": 90,
    "Espresso": 70,
    "Cold Coffee": 100,
    "Hot Chocolate": 120,
    "Green Tea": 40,
    "Black Coffee": 60,
    "Milkshake": 150,
    "Burger": 120,
    "Veg Sandwich": 90,
    "Cheese Sandwich": 110,
    "French Fries": 80,
    "Pizza": 250,
    "Pasta": 180,
    "Noodles": 140,
    "Momos": 100,
    "Garlic Bread": 90,
    "Brownie": 70,
    "Ice Cream": 60,
    "Soft Drink": 40,
    "Water Bottle": 20
}

print("Welcome to our Cafe\n")

print("------ MENU ------")
for item, price in menu.items():
    print(f"{item:<20} Rs.{price}")

order_total = 0

order_item = input("\nPlease enter the item you want to order: ").title()

if order_item in menu:
    order_total += menu[order_item]
    print(f"{order_item} added to your order.")

    order = input("Do you want to order anything else? (yes/no): ").lower()

    if order == "yes":
        order_item = input("Please enter the item you want to order: ").title()

        if order_item in menu:
            order_total += menu[order_item]

    print(f"Your total bill is: Rs. {order_total}")

else:
    print("Sorry, we don't have that item on the menu.")