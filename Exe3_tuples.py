# 1. Create a tuple for a patient (Name, Age, Blood Pressure, Heart Rate)
patient1 = ("Alex mupima", 45, "120/80", 72)
print("Patient Record:", patient1)

# 2. Access and print the patient’s age and heart rate
print("\nAge:", patient1[1])
print("Heart Rate:", patient1[3])

# 3. Explanation: Why tuples are suitable
print("""
Tuples are suitable for storing patient vitals because:
- They are immutable (cannot be changed), which ensures data integrity.
- Patient vitals should not be altered accidentally once recorded.
- Tuples are faster and more memory efficient than lists for fixed data.
""")

# 4. Convert the tuple to a list, update the heart rate, and convert back to tuple
patient_list = list(patient1)
patient_list[3] = 75  # updated heart rate
patient1_updated = tuple(patient_list)
print("\nUpdated Patient Record:", patient1_updated)

# 5. Create a tuple of 5 patients
patients = (
    ("Alex mupima", 45, "120/80", 72),
    ("Alice Smith", 34, "110/70", 68),
    ("Michael Lee", 52, "135/85", 80),
    ("Sarah Kim", 29, "115/75", 70),
    ("David Brown", 60, "140/90", 76)
)

# Extract all names
names = [p[0] for p in patients]
print("\nAll Patient Names:", names)
