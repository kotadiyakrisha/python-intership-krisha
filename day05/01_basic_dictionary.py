marks = {"Miraj": 78,"Darshit":92,"Rensi":85,"Drupal":88}
avg = sum(marks.values())/len(marks)
topper = max(marks,key=marks.get)
print("Average:",avg,"| Topper:",topper)

text = "Internship"
char_count = {}
for ch in text:
    char_count[ch] = char_count.get(ch,0) + 1
    print("Character counts:",char_count)

d1 = {"a":1,"b":2}
d2 = {"c":3,"d":4}
merged = {**d1,**d2}
print("Merged:",merged)

inverted = {v:k for k,v in d1.items()}
print("Inverted:",inverted)