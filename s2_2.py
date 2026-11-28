
s1=int(input("Enter your marks of subject 1: "))
s2=int(input("Enter your marks of subject 2: "))
s3=int(input("Enter your marks of subject 3: "))
s4=int(input("Enter your marks of subject 4: "))
s5=int(input("Enter your marks of subject 5: "))

marks=s1+s2+s3+s4+s5

percentage=(marks/500)*100

if (percentage>=75):
    print("percentage:",percentage)
    print("Distinction")
elif (percentage>=60):
    print("Percentage:",percentage)
    print("First")
elif (percentage>=50):
    print("Percentage:",percentage)
    print("Second")
elif (percentage>=35):
    print("Percentage:",percentage)
    print("Pass")
else:
    print("Fail") 