numList = [3, 5, 7, 2, 8, 1]
largest = numList[0]
smallest = numList[0]   
for num in numList:
    if num > largest:
        largest = num
    elif num < smallest:
        smallest = num

print("Largest element:", largest)
print("Smallest element:", smallest)