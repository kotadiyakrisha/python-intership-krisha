title = input("Enter meta title: ")
desc = input("Enetr meta description: ")
t_len = len(title)
d_len = len(desc)
print(f"Title length: {t_len}")
if t_len > 60:
 print("Warning: Title is over 60 characters.")
elif t_len < 30:
 print("Warning: Title is under 30 characters.")
print(f"Description length: {d_len}")
if d_len >160:
 print("Warning: Description is over 160 characters.")
elif d_len < 70:
 print("Warning: Description is under 70 characters.")
