r1 = int(input("Enter rows of Matrix A: "))
c1 = int(input("Enter columns of Matrix A: "))

A = []

print("Enter elements of Matrix A:")
for i in range(r1):
    row = []
    for j in range(c1):
        row.append(int(input(f"A[{i}][{j}] = ")))
    A.append(row)

r2 = int(input("Enter rows of Matrix B: "))
c2 = int(input("Enter columns of Matrix B: "))

B = []

print("Enter elements of Matrix B:")
for i in range(r2):
    row = []
    for j in range(c2):
        row.append(int(input(f"B[{i}][{j}] = ")))
    B.append(row)

if c1 != r2:
    print(f"Matrix multiplication is not possible")
else:
    C = []

    for i in range(r1):
        row = []
        for j in range(c2):
            s = 0
            for k in range(c1):
                s += A[i][k] * B[k][j]
            row.append(s)
        C.append(row)

    print(f"Result Matrix:")
    for row in C:
        print(row)