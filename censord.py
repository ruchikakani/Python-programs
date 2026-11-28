words = ["donkey" , "for"]
with open("file.txt","r") as f:
    c = f.read()

for word in words:
    n = c.replace(word,'#'*len(word))

with open("file.txt","w") as f:
    f.write(n)
