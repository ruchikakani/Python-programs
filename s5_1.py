students = []

n = int(input("Enter number of students: "))

for i in range(n):
    roll_no = int(input("Enter roll number: "))
    name = input("Enter student name: ")
    marks = float(input("Enter marks: "))

    students.append((roll_no, name, marks))
rank_list = sorted(students, key=lambda x: x[2], reverse=True)    
print("\n--- Student Rank List ---")
print("Rank\tRoll No\tName\tMarks")

for rank, student in enumerate(rank_list, start=1):
    print(f"{rank}\t{student[0]}\t{student[1]}\t{student[2]}")