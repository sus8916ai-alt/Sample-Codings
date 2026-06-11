for i in range(1, 5+1):
    name = input(f"Enter the name of student {i}: ")
    marks = float(input(f"Enter the marks of {name}: "))
    if i == 1:
        highest_marks = marks
        highest_scorer = name
    else:
        if marks > highest_marks:
            highest_marks = marks
            highest_scorer = name
print(f"The highest marks are {highest_marks} scored by {highest_scorer}.")