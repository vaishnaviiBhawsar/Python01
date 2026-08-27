from collections import ChainMap

# First dictionary
student = {
    "name": "Vaishnavi",
    "age": 20
}

# Second dictionary
college = {
    "city": "Indore",
    "course": "BSC"
}

# Creating a ChainMap
cm = ChainMap(student, college)

# Display ChainMap
print("ChainMap:")
print(cm)

# Access values
print("\nStudent Name:", cm["name"])
print("City:", cm["city"])
print("Course:", cm["course"])
