animalList = ["Cat", "Dog", "Rabbit", "Lion", "Tiger"]
newAnimal = input("Enter a new animal to add to the list: ")    
position = int(input("Enter the position to insert the new animal (0-based index): "))
if position < 0 or position > len(animalList):
    print("Invalid position. Please enter a position between 0 and", len(animalList))       
else:
    animalList.insert(position, newAnimal)
    print("Updated animal list:", animalList)