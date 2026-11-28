s = input("Enter a string: ")

print(f"Original String = {s}")

print(f"Find 'a' = {s.find('a')}")
print(f"Replace = {s.replace('a', '@')}")
print(f"Split = {s.split()}")

words = s.split()
print(f"Join = {'-'.join(words)}")

print(f"Strip = {'  ' + s + '  '.strip()}")
print(f"Startswith 'H' = {s.startswith('H')}")
print(f"Endswith 'n' = {s.endswith('n')}")
print(f"Count of 'a' = {s.count('a')}")
print(f"Upper = {s.upper()}")
print(f"Lower = {s.lower()}")
print(f"Title = {s.title()}")
print(f"Zfill = {s.zfill(20)}")
print(f"Center = {s.center(30, '*')}")