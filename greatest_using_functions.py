# WAP using functions to find greatest of three numbers

a=int(input("Enter a value of a:"))
b=int(input("Enter a value of b:"))
c=int(input("Enter a value of c:"))

def greatest():
    #using nested if else
    if(a > b):
        if(a > c):
            print(f"{a} is greatest.")
        else:
            print(f"{b} is greatest.")    
    else:
        if(b > c):
            print(f"{b} is greatest.")
        else: 
            print(f"{c} is greatest.")        

greatest()               