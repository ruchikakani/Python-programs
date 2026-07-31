n=int(input("Enter a number: "))

def sum(n):
    if (n==1):
        return 1
    if (n==0):
        return 0
    return n+sum(n-1)

a=sum(n)

print(f"the sum of {n} natural numbers is : {a}")
    