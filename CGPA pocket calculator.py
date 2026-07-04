print("PERSONAL POCKET CGPA CALCULATOR")

totalPoint = 0
totalUnit = 0

semester = int(input("Enter number of semesters: "))

for step in range(semester):

    print()
    print("Semester", step + 1)

    gpa = float(input("Enter GPA: "))
    unit = int(input("Enter total units: "))

    totalPoint = totalPoint + (gpa * unit)
    totalUnit = totalUnit + unit

cgpa = totalPoint / totalUnit

print()
print("CGPA =", cgpa)

if cgpa >= 4.50:
    print("First Class")

elif cgpa >= 3.50:
    print("Second Class Upper")

elif cgpa >= 2.40:
    print("Second Class Lower")

elif cgpa >= 1.50:
    print("Third Class")

else:
    print("Pass")