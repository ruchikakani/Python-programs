paragraph = input("Enter a paragraph: ")

words = paragraph.lower().split()

frequency = {}

for word in words:
    word = word.strip(".,!?;:\"'()[]{}")
    frequency[word] = frequency.get(word, 0) + 1

sorted_words = sorted(frequency.items(), key=lambda x: x[1], reverse=True)

print("\nWord Frequency:")
for word, count in sorted_words:
    print(word, ":", count)