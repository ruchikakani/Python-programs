#write a program to find out whether a student hsas passed or failed 

marks_1 = int(input("Enter marks 1:"))
marks_2 = int(input("Enter marks 2:"))
marks_3 = int(input("Enter marks 3:"))

#each subject contains 100 marks
total_percentage =(100*(marks_1+marks_2+marks_3))/300

#marks should be greater than 33 in each subject and total percentage should greater than 40%
if(total_percentage>40 and marks_1>33 and marks_2>33 and marks_3>33):
    print("passed")
else:
    print("failed,try again next year")

