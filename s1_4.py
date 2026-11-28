import math

a=float(input("enter side 1:"))
b=float(input("enter side 2:"))
c=float(input("enter side 3:"))

if (a+b>c) and (b+c>a) and (a+c>b):
    s=(a+b+c)/2
    area=math.sqrt(s*(s-a)*(s-b)*(s-c))
    print("sides are valid.")
    print(f"area of a triangle is:{area}")

else:
    print("sides are not valid.")    