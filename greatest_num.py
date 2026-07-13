#write a program to find greatest of four numbers entered by user

a=int(input("enter number 1:"))
b=int(input("enter number 2:"))
c=int(input("enter number 3:"))
d=int(input("enter number 4:"))

if(a>b and a>c and a>d):
    print(f"{a} is greatest number")
elif( b>a and b>c and b>d):
    print(f"{b} is greatest number")
elif(c>a and c>b and c>d):
    print(f"{c} is greatest number")
else:
    print(f"{d} is greatest number")
