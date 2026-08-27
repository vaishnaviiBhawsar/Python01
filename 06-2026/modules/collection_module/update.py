from collections import ChainMap

student = {
    "name": "Vaishnavi",
    "age": 20
}

college = {
    "city": "Indore",
    "course": "Bsc"
}

cm = ChainMap(student, college)

print("Before Update")
print(cm)

# Update Existing Key
cm["age"] = 21

# Add New Key
cm["branch"] = "Computer Science"

print("\nAfter Update")
print(cm)

print("\nStudent Dictionary")
print(student)

print("\nCollege Dictionary")
print(college)