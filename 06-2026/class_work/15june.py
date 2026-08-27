def main():    
    a = int(input("enter value of first number"))
    b = int(input("enter value of second number"))

print('''
      1. addition 
      2. substraction
      3. multiplication
      4. division''')

choice = int(input("Enter choice"))
match choice:
    case 1:
        add = (a,b)
    case 2:
        sub = (a - b)