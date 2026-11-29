# write a program that reads a text file named "this.txt" and creates a copy of it named "this_copy.txt".

with open("this.txt", "r") as f:
    content = f.read()

with open("this_copy.txt", "w") as f:
    f.write(content)