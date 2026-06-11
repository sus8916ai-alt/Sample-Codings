numList = [8,9,5,6,3,4,1,7,2,3]
oddlist = []
evenlist = []
for num in numList:
    if num%2==0:
        evenlist.append(num)
    else:
        oddlist.append(num)

print("Even numbers in the list:", evenlist)
print("Odd numbers in the list:", oddlist)