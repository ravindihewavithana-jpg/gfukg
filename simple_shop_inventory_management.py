# Shop Inventory Management System

items = []


# Find an item using its code
def search(code):
    for item in items:
        if item["code"] == code:
            return item
    return None


# Add a new item
def add_item():
    code = input("Enter item code: ")
    name = input("Enter item name: ")
    price = float(input("Enter unit price: "))
    quantity = int(input("Enter quantity: "))

    item = {
        "code": code,
        "name": name,
        "price": price,
        "quantity": quantity
    }
    items.append(item)
    print("Item added successfully!")


# Display all items
def view_items():
    if len(items) == 0:
        print("No items in the shop.")
    else:
        for item in items:
            print("Code:", item["code"])
            print("Name:", item["name"])
            print("Price: Rs.", item["price"])
            print("Quantity:", item["quantity"])
            print("-------------------")


# Search for an item
def search_item():
    code = input("Enter item code: ")
    item = search(code)

    if item == None:
        print("Item not found.")
    else:
        print("Name:", item["name"])
        print("Price: Rs.", item["price"])
        print("Quantity:", item["quantity"])


# Calculate the bill
def calculate_bill(price, quantity):
    return price * quantity


# Sell an item
def sell_item():
    code = input("Enter item code: ")
    item = search(code)

    if item == None:
        print("Item not found.")
    else:
        quantity = int(input("Enter quantity to sell: "))

        if quantity <= item["quantity"] and quantity > 0:
            bill = calculate_bill(item["price"], quantity)
            item["quantity"] = item["quantity"] - quantity
            print("Sale successful!")
            print("Total bill: Rs.", bill)
        else:
            print("Not enough stock or invalid quantity.")


# Restock an item
def restock_item():
    code = input("Enter item code: ")
    item = search(code)

    if item == None:
        print("Item not found.")
    else:
        quantity = int(input("Enter quantity to add: "))
        if quantity > 0:
            item["quantity"] = item["quantity"] + quantity
            print("Stock updated!")
        else:
            print("Enter a quantity greater than zero.")


# Show items with less than 5 in stock
def low_stock():
    found = False

    for item in items:
        if item["quantity"] < 5:
            print(item["name"], "- Quantity:", item["quantity"])
            found = True

    if found == False:
        print("No low stock items.")


# Main menu
while True:
    print("\nSHOP INVENTORY MANAGEMENT SYSTEM")
    print("1. Add Item")
    print("2. View Items")
    print("3. Search Item")
    print("4. Sell Item")
    print("5. Restock Item")
    print("6. Show Low Stock Items")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_item()
    elif choice == "2":
        view_items()
    elif choice == "3":
        search_item()
    elif choice == "4":
        sell_item()
    elif choice == "5":
        restock_item()
    elif choice == "6":
        low_stock()
    elif choice == "7":
        print("Thank you!")
        break
    else:
        print("Invalid choice.")
