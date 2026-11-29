# write a program that reads a text file named "words.txt" and prints the line number of word Python found in the file

with open("words.txt", "r") as f:
    lines = f.readlines()

line_num = 1
for line in lines:
    if "Python" in line:
        print(f"The word 'Python' is present in the file. The line number is: {line_num }")
        break
    line_num += 1
else:
    print("The word 'Python' is not present in the file.")  