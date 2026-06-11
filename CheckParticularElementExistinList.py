foodList =  ["Pizza", "Burger", "Pasta", "Sushi", "Litti-Chokha", "Dosa", "Idli", "Vada", "Pav Bhaji", "Chole Bhature"]
itemToCheck = input("Enter the food item to check: ")
if itemToCheck in foodList:
    print(itemToCheck, "is in the food list.")
else:
    print(itemToCheck, "is not in the food list.")