n = int(input("Enter number of elements: "))

lst = []

for i in range(n):
    x = int(input(f"Enter element {i+1}: "))
    lst.append(x)

print(f"List = {lst}")

mean = sum(lst) / n

lst.sort()

if n % 2 == 0:
    median = (lst[n // 2 - 1] + lst[n // 2]) / 2
else:
    median = lst[n // 2]

freq = {}

for i in lst:
    if i in freq:
        freq[i] += 1
    else:
        freq[i] = 1

max_freq = max(freq.values())

mode = []

for key, value in freq.items():
    if value == max_freq:
        mode.append(key)

print(f"Sorted List = {lst}")
print(f"Mean = {mean}")
print(f"Median = {median}")
print(f"Mode = {mode}")