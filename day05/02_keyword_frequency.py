text = input("Enetr blog paragraph: ").lower()
stop_words = {"the","is","a","and","to","of","in"}
for p in ".,!?":
    text =text.replace(p, "")
words = text.split()

counts = {}
for w in words:
    if w not in stop_words:
        counts[w] = counts.get(w,0) + 1

top_10 = sorted(counts.items(),key=lambda x:x[1],reverse=True)[:10]

print("\nTop 10 Keywords:")
for word,count in top_10:
    print(f"{word}:{count}")