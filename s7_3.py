def smallest(filename):
    with open(filename, "r") as file:
        data = file.read().split(",")
    
    numbers = [int(x) for x in data]
    return min(numbers)

filename = "number.txt"
result = smallest(filename)

print("Smallest value is:", result)


