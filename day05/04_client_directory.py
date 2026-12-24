clients = {
    "C1": {"name": "Apex Tech", "service": "SEO", "fee": 15000, "city": "Rajkot"},
    "C2": {"name": "Bloom Cafe", "service": "Social Media", "fee": 8000, "city": "Ahmedabad"},
    "C3": {"name": "Crest Motors", "service": "Web Dev", "fee": 25000, "city": "Rajkot"},
    "C4": {"name": "Delta Foods", "service": "Ads", "fee": 12000, "city": "Surat"},
    "C5": {"name": "Echo Studio", "service": "Branding", "fee": 9500, "city": "Ahmedabad"}
}

print("Clients paying above 10,000:")
for cid, info in clients.items():
    if info["fee"] > 10000:
        print(f"- {info['name']} ({info['fee']})")

# Group client names by city
city_groups = {}
for info in clients.values():
    city = info["city"]
    city_groups.setdefault(city, []).append(info["name"])

print("\nClients grouped by city:")
for city, names in city_groups.items():
    print(f"{city}: {', '.join(names)}")