title = input("Enter blog title: ")
slug = ""
for ch in title.lower():
    if ch.isalnum() or ch == " ":
        slug += ch
slug = "-".join(slug.split())
print("Slug:",slug)