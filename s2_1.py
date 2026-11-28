num=int(input("Enter any number: "))
if (num<0):
    print(f"{num} is a negative number")
elif (num>0):
    print(f"{num} is a positive number")
elif (num==0):
    print(f"{num} is zero")
else:
    print("Wrong input!")
