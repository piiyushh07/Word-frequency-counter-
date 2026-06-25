text = input("Enter a passage:\n")
words = text.lower().split()
frequency = {}

for word in words:
    word = word.strip(".,!?;:")
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1
top_words = sorted(frequency.items(), key=lambda x: x[1], reverse=True)
print("\nWord Frequencies:")
for word, count in frequency.items():
    print(word, ":", count)
print("\nTop 5 Most Frequent Words:")
top5 = [(word, count) for word, count in top_words[:5]]

for word, count in top5:
    print(word, ":", count)
