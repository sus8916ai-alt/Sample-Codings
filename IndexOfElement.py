numList = [3, 5, 7, 2, 8, 1, 15]

TestVal= int(input("Enter the value to find the index: "))

if TestVal in numList:
    index = numList.index(TestVal)
    print(f"The index of {TestVal} is: {index}")
else:
    print(f"{TestVal} is not found in the list.")