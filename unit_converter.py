#simple unit converter
print("This is a simple unit converter:")

print("1.meter to Km & miles")
print("2.gram to Kg & lbs")
print("3.mililitres to litres & gallons")

choice = int(input("Enter your choice (1-3): "))
value = float(input("Enter the value to convert: "))

if choice==1:
    km=value*0.001
    miles=value*0.000621371
    print(f"meter to km:{km}")
    print(f"meter to miles:{miles}")
elif choice==2:
    kg=value*0.001
    Ibs=value*0.00220462
    print(f"gram to kg:{kg}")
    print(f"gram to Ibs:{Ibs}")
elif choice==3:
    litre=value*0.001
    gallon=value*0.000264172
    print(f"ml to litres:{litre}")
    print(f"ml to gallons:{gallon}")
else:
    print(f"Invalid choice!")