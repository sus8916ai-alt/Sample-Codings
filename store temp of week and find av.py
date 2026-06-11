weekList = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
total_temp = 0

for i in range (len(weekList)):
    temp = float(input(f"Enter the temperature for day {i}: "))
    total_temp += temp

average_temp = total_temp / len(weekList)
print(f"The average temperature for the week is: {average_temp:.2f}")