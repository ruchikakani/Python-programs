n = int(input("Enter number of students: "))

with open("students.txt", "w") as file:
    for i in range(n):
        name = input("Enter student name: ")
        roll = input("Enter roll number: ")
        marks = float(input("Enter marks: "))

        file.write(f"{name},{roll},{marks}\n")

students = []

with open("students.txt", "r") as file:
    for line in file:
        name, roll, marks = line.strip().split(",")
        students.append((name, roll, float(marks)))

average = sum(student[2] for student in students) / len(students)

print("\nAverage Marks:", average)
print("Students scoring above average:")

for name, roll, marks in students:
    if marks > average:
        print("Name: ", name, " , Roll: ", roll, " , Marks: ", marks)