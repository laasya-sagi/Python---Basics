# Here’s a simple and clear case scenario for a Python Cafe Management Project — without using file handling or OOPs (Object-Oriented Programming) — suitable for beginner or intermediate level projects.

# ☕ Cafe Management System – Case Scenario
# 🎯 Project Goal:

# To build a menu-based Python program that allows the cafe staff to take customer orders, calculate the total bill, and display the final order summary — all using basic Python concepts like lists, dictionaries, loops, and conditionals.

# 🏪 Case Scenario:

# You are developing a Cafe Management System for a small cafe named “Café Bliss”.
# The system helps the cashier manage customer orders efficiently using a command-line program.

# 🍔 Requirements / Features:

# Display Menu

# The cafe offers 3 categories:

# Beverages (Tea, Coffee, Cold Coffee, Milkshake)

# Snacks (Sandwich, Burger, Fries, Pizza)

# Desserts (Ice Cream, Brownie, Pastry)

# Take Order

# The cashier enters the item number and quantity.

# The system checks if the item exists in the menu.

# The system adds the item and total price to the customer’s bill.

# Show Current Order

# Displays all ordered items, their quantity, and total cost so far.

# Generate Final Bill

# Calculates the subtotal, tax (e.g., 5%), and grand total.

# Shows a thank-you message with order summary.

# Exit Option

# Ends the program after printing the final bill.

# 🧠 Python Concepts Used:

# Dictionaries → To store menu items and their prices

# Loops (while) → For repeating the order process

# Conditionals (if-elif-else) → For menu selection and validation

# Basic arithmetic → For calculating totals and tax

# 📋 Sample Data (Menu Example):
# menu = {
#     1: ["Tea", 20],
#     2: ["Coffee", 30],
#     3: ["Cold Coffee", 50],
#     4: ["Milkshake", 60],
#     5: ["Sandwich", 40],
#     6: ["Burger", 70],
#     7: ["Fries", 50],
#     8: ["Pizza", 120],
#     9: ["Ice Cream", 40],
#     10: ["Brownie", 80],
#     11: ["Pastry", 60]
# }

# 💡 Flow of the Program:

# Display the full menu.

# Ask user (cashier):

# Enter item number and quantity

# Or enter 0 to finish ordering

# Keep adding items to an order list.

# When finished, calculate the total and tax.

# Display final bill.

# Exit the program.

# 🧾 Expected Output (Example):
# ----- Welcome to Café Bliss -----
# 1. Tea - ₹20
# 2. Coffee - ₹30
# 3. Cold Coffee - ₹50
# ...
# 11. Pastry - ₹60

# Enter item number to order (0 to finish): 2
# Enter quantity: 2
# Added 2 x Coffee = ₹60

# Enter item number to order (0 to finish): 8
# Enter quantity: 1
# Added 1 x Pizza = ₹120

# Enter item number to order (0 to finish): 0

# ---- BILL SUMMARY ----
# Coffee x2 = ₹60
# Pizza x1 = ₹120
# -----------------------
# Subtotal: ₹180
# Tax (5%): ₹9.0
# Grand Total: ₹189.0

# Thank you for visiting Café Bliss! ☕



# code
menu={
    "Beverages" : {
        1: ["Tea", 20],
        2: ["Coffee", 30],
        3: ["Cold Coffee", 50],
        4: ["Milkshake", 60],
    },
    "Snacks": {
        5: ["Sandwich", 40],
        6: ["Burger", 70],
        7: ["Fries", 50],
        8: ["Pizza", 120],
    },
    "Desserts":{
        9: ["Ice Cream", 40],
        10: ["Brownie", 80],
        11: ["Pastry", 60]
    }
}
def show_menu():
    print("----- Welcome to Café Bliss -----")
    print("------------Cafe Menu------------")
    for category,items in menu.items():
        print(f"{category}:")
        for item_no , (name,price) in items.items():
            print(f"{item_no}. {name} ${price}")

def dis_order():
    item_no=int(input("Enter item number to order:"))
    quantity=int(input("Enter the quantity:"))
    for category , items in menu.items():
        if item_no in items:
            name, price=items[item_no]
            total=price*quantity
            print(f"\nYou ordered: {name} x {quantity}")
            print(f"Total amount: ₹{total}")
            return name , price , quantity , total
print("Invalid , check the Menu Again.")



# diaplay
show_menu()
orders=[]
grand_total=0
order=input("Do you want to place the order (yes/no):").lower()
while True:
    if order=="yes":
        res=dis_order()
        if res:
            orders.append(res)
            grand_total+=res[3]
        more=input("Do you want anything else (yes/no):").lower()
        if more!="yes":
            print("Thankyou.\n-----Here is your Bill.-----")
             # ---- BILL SUMMARY ----
            print("\n# ---- BILL SUMMARY ----")
            for name, price, quantity, total in orders:
                 print(f"{name} x{quantity} = ₹{total}")
            print("-------------------------")
            print(f"Subtotal: ₹{grand_total}")
            tax = round(grand_total * 0.05, 2)
            print(f"Tax (5%): ₹{tax}")
            print(f"Grand Total: ₹{grand_total + tax}")
            print("\n# Thank you for visiting Café Bliss! ☕")
            break

    elif order=="no":
        print("Thank you .\nWe hope to see you again.")
        break
    else:
        print("Invalid input , Please type 'yes' or 'no':")
        order=input("Do you want to place the order (yes/no):").lower()


