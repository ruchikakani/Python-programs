try:
    num = int(input("Enter a number: "))
    divisor = int(input("Enter divisor: "))

    print("Division:", num / divisor)

    numbers = [10, 20, 30]
    index = int(input("Enter list index (0-2): "))
    print("List value:", numbers[index])

    student = {"name": "Riya", "marks": 85}
    key = input("Enter dictionary key (name/marks): ")
    print("Value:", student[key])

    value = input("Enter a number for TypeError test: ")
    print("Result:", value + 10)

    filename = input("Enter filename: ")
    with open(filename, "r") as file:
        print(file.read())

except ValueError:
    print("ValueError: Invalid value entered.")

except TypeError:
    print("TypeError: Invalid operation between different data types.")

except IndexError:
    print("IndexError: List index is out of range.")

except KeyError:
    print("KeyError: Dictionary key not found.")

except ZeroDivisionError:
    print("ZeroDivisionError: Cannot divide by zero.")

except FileNotFoundError:
    print("FileNotFoundError: File does not exist.")

finally:
    print("Finally block executed.")