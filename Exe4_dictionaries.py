# Exercise 4: Dictionaries in E-Commerce (Retail Sector)

# 1. Create a dictionary with 5 products and stock quantities
inventory = {
    "Laptop": 15,
    "Headphones": 8,
    "Smartphone": 25,
    "Keyboard": 12,
    "Mouse": 5
}
print("Initial Inventory:", inventory)

# 2. Add a new product and update an existing one
inventory["Smartwatch"] = 18      # new product
inventory["Mouse"] = 10           # update stock quantity
print("\nAfter Adding & Updating:", inventory)

# 3. Function to return products with stock less than 10
def low_stock_products(inv):
    return [product for product, qty in inv.items() if qty < 10]

print("\nProducts with stock less than 10:", low_stock_products(inventory))

# 4. Delete a discontinued product and display dictionary
del inventory["Keyboard"]
print("\nAfter Removing 'Keyboard':", inventory)

# 5. Loop through dictionary using .items()
print("\nFinal Inventory List:")
for product, qty in inventory.items():
    print(f"{product}: {qty}")
