# Function to check whether a number is perfect
def is_perfect(num):
    sum_divisors = 0

    for i in range(1, num):
        if num % i == 0:
            sum_divisors += i

    return sum_divisors == num


# Check a single number
n = int(input("Enter a number: "))

if is_perfect(n):
    print(n, "is a Perfect Number.")
else:
    print(n, "is not a Perfect Number.")

# Print all perfect numbers up to 1000
print("\nPerfect numbers up to 1000 are:")
for i in range(1, 1001):
    if is_perfect(i):
        print(i)