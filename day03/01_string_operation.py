#1.count vowels in a sentence
sentence = input("Enter a sentence: ")
count = 0
for ch in sentence.lower():
    if ch in "aeiou":
        count += 1
print("Vowels:",count)

#2.check palindrome
word = input("Enter a word: ")
if word == word[::-1]:
    print("Palindrome: Yes")
else:
    print("Palindrome: No")

#3.reverse a string
text = input("Enter text to reverse: ")
print("Reversed:",text[::-1])

#4.count words
words = sentence.split()
print("Word count:",len(words))

#5.capitalise each word
print("Capitalised:",sentence.title())

#6.remove all spaces
print("Without spaces:",sentence.replace(" ",""))