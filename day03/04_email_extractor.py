paragraph = input("Paste paragraph: ")
words = paragraph.split()

for word in words:
    if "@" in word:
        print(word.split(".,!?"))