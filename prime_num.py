n=int(input("enter a number:"))

for i in range(2,n):
    if(n%i)==0:
        print("num is not prime")
        break
else:    
    print("num is prime")   


 #if any num is divisible by any other num then it is not a prime number   