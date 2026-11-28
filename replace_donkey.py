s="donkey"
with open("donkey.txt","r") as f:
    c = f.read()
newc = c.replace("donkey" , "######")

with open("donkey.txt","w") as f:
    f.write(newc)
