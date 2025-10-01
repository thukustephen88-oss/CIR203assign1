import numpy as np
import sys

print("===========================================================")
print("  CIR 203 Practical Home Work 1 Solution")
print("===========================================================")

# --- Exercise 1: Arrays in Financial Analytics (NumPy) ---
print("\n--- Exercise 1: Arrays in Financial Analytics (20 Marks) ---")

# 1. Create a 2D array (4x6)
np.random.seed(42) # Set seed for consistent output
transaction_volumes = np.random.randint(500, 1501, size=(4, 6))
print("\n1. Transaction Volumes (4 Branches x 6 Months):\n", transaction_volumes)

# 2. Calculate total transactions per branch
total_transactions_per_branch = np.sum(transaction_volumes, axis=1)
print("\n2. Total Transactions Per Branch:\n", total_transactions_per_branch)

# 3. Identify the branch with the highest total transactions
branch_index_highest = np.argmax(total_transactions_per_branch)
highest_total = total_transactions_per_branch[branch_index_highest]
print(f"\n3. Branch with Highest Total Transactions: Branch {branch_index_highest + 1}")
print(f"   Total Transactions: {highest_total}")

# 4. Compute the average monthly transaction volume across all branches
average_monthly_volume_across_all = np.mean(transaction_volumes)
print(f"\n4. Average Monthly Transaction Volume Across All: {average_monthly_volume_across_all:.2f}")

# 5. Reshape the array and explain implications
try:
    reshaped_volumes = transaction_volumes.reshape(3, 8)
    print("\n5. Reshaped Array (3x8):\n", reshaped_volumes)
    print("   Implications: Reshaping keeps the 24 elements but changes the view.")
    print("   - **Contextual Loss**: The clear meaning of 4 Branches and 6 Months is lost.")
    print("   - **Data Preservation**: The underlying values and total sum remain unchanged.")
except ValueError as e:
    print(f"\n5. Reshaping failed: {e}")

print("\n" + "="*60 + "\n")

# --- Exercise 2: Lists in Logistics Management (20 Marks) ---
print("--- Exercise 2: Lists in Logistics Management ---")

# 1. Create a list of 10 delivery routes
delivery_routes = [
    "North Loop 1", "South Region 5", "Central Depot A", "East Highway 3",
    "West Industrial Zone", "Northern Suburb B", "Coastal Route 7",
    "Metro Area 2", "Valley Run 9", "New Town Express"
]
print("\n1. Initial List of Routes:\n", delivery_routes)

# 2. Append a new route and remove a discontinued one
delivery_routes.append("Airport Cargo Link")
delivery_routes.remove("Valley Run 9")
print(f"\n2. Updated List (Appended 'Airport Cargo Link', Removed 'Valley Run 9'):\n", delivery_routes)

# 3. Sort the list alphabetically and reverse it
delivery_routes.sort()
print("\n3a. Routes Sorted Alphabetically:\n", delivery_routes)
delivery_routes.reverse()
print("3b. Routes Reversed:\n", delivery_routes)

# 4. Count how many routes start with the letter “N”
count_n_routes = sum(1 for route in delivery_routes if route.startswith('N'))
print(f"\n4. Count of Routes Starting with 'N': {count_n_routes}")

# 5. Use list comprehension for routes longer than 10 characters
long_routes = [route for route in delivery_routes if len(route) > 10]
print("\n5. Routes Longer than 10 Characters (List Comprehension):\n", long_routes)

print("\n" + "="*60 + "\n")

# --- Exercise 3: Tuples in Medical Records (20 Marks) ---
print("--- Exercise 3: Tuples in Medical Records ---")

# 1. Create a tuple for a patient
patient_vitals = ("Alice Johnson", 45, "130/85", 72)
print("\n1. Patient Vitals Tuple:\n", patient_vitals)

# 2. Access and print the patient’s age and heart rate
patient_age = patient_vitals[1]
patient_heart_rate = patient_vitals[3]
print(f"\n2. Patient Age: {patient_age}, Heart Rate: {patient_heart_rate} bpm")

# 3. Explain why tuples are suitable
print("\n3. Suitability of Tuples:")
print("   - Tuples are **immutable** (cannot be changed), which is vital for medical records to ensure **data integrity** and prevent accidental alteration of historical patient data.")

# 4. Convert, update the heart rate, and convert back
vitals_list = list(patient_vitals)
vitals_list[3] = 78 # Update Heart Rate
updated_vitals_tuple = tuple(vitals_list)
print("\n4. Converted to list, updated, and converted back to Tuple:\n", updated_vitals_tuple)

# 5. Create a tuple of 5 patients and extract all names
patients_data = (
    ("Bob Smith", 62, "145/90", 68),
    ("Cathy Lee", 28, "115/70", 85),
    ("David Kim", 50, "125/80", 75),
    ("Eve Perez", 35, "120/75", 80),
    ("Frank Hall", 70, "150/95", 65)
)
all_names = [patient[0] for patient in patients_data]
print("\n5. Extracted Names (from Tuple of 5 Patients):\n", all_names)

print("\n" + "="*60 + "\n")

# --- Exercise 4: Dictionaries in E-Commerce (20 Marks) ---
print("--- Exercise 4: Dictionaries in E-Commerce ---")

# 1. Create a dictionary
product_inventory = {
    "Laptop Pro X": 55,
    "Wireless Mouse Z": 150,
    "Mechanical Keyboard M": 8,
    "Webcam HD 1080": 42,
    "USB-C Hub 7-in-1": 15
}
print("\n1. Initial Inventory Dictionary:\n", product_inventory)

# 2. Add a new product and update the quantity
product_inventory["Monitor 4K 27"] = 25
product_inventory["Laptop Pro X"] = 48
print("\n2. Updated Inventory (Added/Updated):\n", product_inventory)

# 3. Write a function to return products with stock less than 10
def get_low_stock_products(inventory):
    # Using list comprehension for efficiency
    low_stock = [product for product, quantity in inventory.items() if quantity < 10]
    return low_stock

low_stock_items = get_low_stock_products(product_inventory)
print("\n3. Products with Stock Less Than 10:\n", low_stock_items)

# 4. Delete a discontinued product and display
del product_inventory["Webcam HD 1080"]
print("\n4. Inventory After Deleting 'Webcam HD 1080':\n", product_inventory)

# 5. Use .items() to loop through and print
print("\n5. Inventory Items (using .items()):")
for product, quantity in product_inventory.items():
    print(f"- {product}: {quantity}")

print("\n===========================================================")