# write a program that reads a text file named "words.txt" and checks if the word "Python" is present in the file.
file = open("words.txt", "r")
data = file.read()
print(data)
print("")

if "Python" in data:
    print("The word 'Python' is present in the file.")
else:
    print("The word 'Python' is not present in the file.")    