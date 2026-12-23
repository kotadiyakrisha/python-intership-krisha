clients = [
    ("Miraj", "Rajkot", 15000),
    ("Darshit", "Ahmedabad", 22000),
    ("Krisha", "Surat", 18000),
    ("Rensi", "Vadodara", 25000),
    ("Drupal", "Mumbai", 30000)
]

total_revenue = 0

for name, city, monthly_fee in clients:
    print(f"Client: {name} | City: {city} | Fee: ₹{monthly_fee}")
    total_revenue += monthly_fee

print("Total Monthly Revenue: ₹", total_revenue)