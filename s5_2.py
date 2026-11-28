
set1 = set(map(int, input("Enter enrollment numbers for Set 1: ").split()))
set2 = set(map(int, input("Enter enrollment numbers for Set 2: ").split()))

print(f"\nSet 1: {set1}")
print(f"Set 2: {set2}")

print("\n--- Union ---")
print(f"Using operator : {set1 | set2}" )
print(f"Using method   : { set1.union(set2)}")

print("\n--- Intersection ---")
print(f"Using operator : {set1 & set2}")
print(f"Using method   : {set1.intersection(set2)}" )

print("\n--- Difference ---")
print(f"Set1 - Set2 using operator : {set1 - set2}")
print(f"Set1 - Set2 using method   : {set1.difference(set2)}")

print("\n--- Symmetric Difference ---")
print(f"Using operator : {set1 ^ set2}")
print(f"Using method   : {set1.symmetric_difference(set2)}")