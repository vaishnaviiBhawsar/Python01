'''ChainMap is a class in the collections module that combines 
multiple dictionaries into a single view without creating a new dictionary. 
It searches dictionaries from left to right and always writes to the first dictionary.'''

student = {
    "name": "vaishnavi",
    "age": 20
}

college = {
    "city": "Indore",
    "college" :"IPS Academy"
}

new = student | college
print(new)


'''d1["age"] = 21
print(new)'''


