class Employee:
    def __init__(self,name,id,salary):
        self.__id = id
        self.__name = name
        self.__salary = salary

    def get_id(self):
        return self.__id
    
    def set_id(self,id):
        self.__id = id

    def get_salary(self):
        return self.__salary
    
    def set_salary(self,salary):
        if salary > 1000:
            self.__salary = salary
        else:
            print("Invalid salary")

    def get_name(self):
        return self.__name
    
    def set_name(self,name):
        if name.strip()!="":
            self.__name = name
        else:
            print("name can't be empty")

e1 = Employee(101,"vaishnavi",50000)
print(e1.get_id())
print(e1.get_name())
print(e1.get_salary())

#s1.set_salary(800)
#s1.set_name(" ")


    
  

    