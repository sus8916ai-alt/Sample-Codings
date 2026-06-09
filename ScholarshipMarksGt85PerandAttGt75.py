name = input("Enter the name of the student: ")
marks = float(input("Enter the marks of the student: "))
attendance = float(input("Enter the attendance percentage of the student: "))
if marks > 85 and attendance > 75:
    print(f"{name} is eligible for the scholarship.")
else:    
    print(f"{name} is not eligible for the scholarship.")