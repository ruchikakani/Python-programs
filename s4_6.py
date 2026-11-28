sentence = input("Enter a sentence: ")

words = sentence.lower().split()

freq = {}

for word in words:
    if word in freq:
        freq[word] += 1
    else:
        freq[word] = 1

result = list(freq.items())
result.sort(key=lambda x: x[1], reverse=True)

print(f"Word Frequency = {freq}")
print(f"Top 3 Most Frequent Words:")

for word, count in result[:3]:
    print(f"{word} : {count}")