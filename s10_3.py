# Merge Sort with step counter

def merge_sort(arr):
    global merge_steps

    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        merge_steps += 1

        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


# Bubble Sort with step counter

def bubble_sort(arr):
    global bubble_steps

    n = len(arr)

    for i in range(n - 1):
        for j in range(n - i - 1):
            bubble_steps += 1

            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr


# User input
n = int(input("Enter number of elements: "))

arr = []

for i in range(n):
    x = int(input("Enter element: "))
    arr.append(x)

# Copies for both algorithms
arr1 = arr.copy()
arr2 = arr.copy()

# Merge Sort
merge_steps = 0
merge_result = merge_sort(arr1)

# Bubble Sort
bubble_steps = 0
bubble_result = bubble_sort(arr2)

print("\nOriginal List:", arr)
print("Merge Sort:", merge_result)
print("Merge Sort Steps:", merge_steps)

print("\nBubble Sort:", bubble_result)
print("Bubble Sort Steps:", bubble_steps)

print("\nComparison")
print("-------------------------")
print("Merge Sort Steps :", merge_steps)
print("Bubble Sort Steps:", bubble_steps)

if merge_steps < bubble_steps:
    print("Merge Sort is faster.")
elif bubble_steps < merge_steps:
    print("Bubble Sort is faster.")
else:
    print("Both have the same number of steps.")