count = 0
with open("f1.txt","r") as f:
    data = f.read()
    print(data)

    nums = data.split(",")

    for i in nums:
        if(int(i) % 2 == 0):
            count+=1
print(count)            