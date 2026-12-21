budget = int(input("Enter budget: "))
city = input("Enter city: ").strip().title()
service = input("Enter service(SEO/App/Other): ").strip().lower()
score = 0
if budget > 50000:
    score += 40
if city in ["Rajkot","Ahmedabad","Surat"]:
    score += 30
if city in ["seo","app"]:
    score += 30
print("Total Score:",score)
if score >= 70:
    print("Lead Category: Hot")
elif score >= 40:
    print("Lead Category: Warm")
else:
    print("Lead Category: Cold")