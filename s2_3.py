a=int(input("Enter a:"))
b=int(input("Enter b:"))
c=int(input("Enter c:"))

greatest=a if a>b and a>c else(b if b>c else c)
print(f"Greatest number using ternary operators:{greatest}")

if (a>b):
    if (a>c):
        print(f"greatest:{a}")
    else:
        print(f"greatest:{c}")
else:
    if(b>c):
        print(f"greatest:{b}")
    else:
        print(f"greatest:{c}")
    
  
        