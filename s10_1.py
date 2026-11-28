def linear_search(arr, key):
    comparisons = 0

    for i in range(len(arr)):
        comparisons += 1

        if arr[i] == key:
            return i, comparisons

    return -1, comparisons


def binary_search(arr, key):
    low = 0
    high = len(arr) - 1
    comparisons = 0

    while low <= high:
        mid = (low + high) // 2
        comparisons += 1

        if arr[mid] == key:
            return mid, comparisons
        elif arr[mid] < key:
            low = mid + 1
        else:
            high = mid - 1

    return -1, comparisons


n = int(input("Enter number of elements: "))

arr = []

for i in range(n):
    x = int(input("Enter element: "))
    arr.append(x)

key = int(input("Enter element to search: "))

# Linear Search
index1, comp1 = linear_search(arr, key)

# Binary Search needs sorted array
arr.sort()

index2, comp2 = binary_search(arr, key)

print("\nSorted Array:", arr)

if index1 != -1:
    print("Linear Search: Element found")
else:
    print("Linear Search: Element not found")

if index2 != -1:
    print("Binary Search: Element found")
else:
    print("Binary Search: Element not found")

print("\nComparison Table")
print("-----------------------------")
print("Search Method\tComparisons")
print("Linear Search\t", comp1)
print("Binary Search\t", comp2)