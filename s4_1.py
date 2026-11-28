lst = [10, 20, 30]
print(f"Original List = {lst}")

lst.append(40)
print(f"After append() = {lst}")

lst.extend([50, 60])
print(f"After extend() = {lst}")

lst.insert(2, 25)
print(f"After insert() = {lst}")

lst.remove(20)
print(f"After remove() = {lst}")

x = lst.pop()
print(f"Popped Element = {x}")
print(f"After pop() = {lst}")

print(f"Index of 30 = {lst.index(30)}")

print(f"Count of 10 = {lst.count(10)}")

lst.sort()
print(f"After sort() = {lst}")

lst.reverse()
print(f"After reverse() = {lst}")

new_lst = lst.copy()
print(f"Copied List = {new_lst}")

lst.clear()
print(f"After clear() = {lst}")