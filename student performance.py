# Student Performance Program

name = input("Enter Student Name: ")

english = float(input("Enter English Marks: "))
maths = float(input("Enter Maths Marks: "))
science = float(input("Enter Science Marks: "))

total = english + maths + science
average = total / 3

print("\n----- Student Report -----")
print("Student Name:", name)
print("Total Marks:", total)
print("Average Marks:", round(average, 2))

if average >= 90:
    grade = "A+"
elif average >= 80:
    grade = "A"
elif average >= 70:
    grade = "B"
elif average >= 60:
    grade = "C"
elif average >= 50:
    grade = "D"
else:
    grade = "F"

print("Grade:", grade)

if average >= 50:
    print("Result: Pass")
else:
    print("Result: Fail")