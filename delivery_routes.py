# 1. Create a list of 10 delivery routes (strings)
routes = [
    "Nairobi-Mombasa",
    "Kisumu-Nakuru",
    "Nairobi-Eldoret",
    "Thika-Muranga",
    "Nakuru-Nyeri",
    "Naivasha-Nairobi",
    "Nairobi-Kisii",
    "Machakos-Embu",
    "Nyeri-Meru",
    "Nanyuki-Nairobi"
]

print("Original routes:", routes)

# 2. Append a new route and remove a discontinued one
routes.append("Garissa-Mombasa")        # new route
routes.remove("Thika-Muranga")          # discontinued route
print("\nAfter update:", routes)

# 3. Sort alphabetically and then reverse
routes.sort()
print("\nAlphabetically sorted:", routes)

routes.reverse()
print("Reversed order:", routes)

# 4. Count how many routes start with 'N'
count_N = sum(1 for r in routes if r.startswith("N"))
print("\nNumber of routes starting with 'N':", count_N)

# 5. Use list comprehension for routes longer than 10 characters
long_routes = [r for r in routes if len(r) > 10]
print("\nRoutes longer than 10 characters:", long_routes)
