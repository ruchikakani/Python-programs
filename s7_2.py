class Student:
    total_students = 0

    def __init__(self, name, gpa):
        self.name = name
        self.gpa = gpa
        Student.total_students += 1

    def display(self):
        print("Name:", self.name)
        print("GPA:", self.gpa)
name1 = input("Enter your name: ")
gpa1 = float(input("Enter your GPA: "))

name2 = input("Enter your name: ")
gpa2 = float(input("Enter your GPA: "))

name3 = input("Enter your name: ")
gpa3 = float(input("Enter your GPA: "))
 

s1 = Student(name1, gpa1)
s2 = Student(name2, gpa2)
s3 = Student(name3, gpa3)

s1.display()
print()

s2.display()
print()

s3.display()
print()

print("Total Students Enrolled:", Student.total_students)