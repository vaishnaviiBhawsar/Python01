class Product:
    def __init__(self,id,title,price):
        self.__id = id
        self.__title = title
        self.__price = price

    @property
    def id(self):
        return self.__id
    
    @id.setter
    def id(self,id):
        self.__id = id

    @property
    def title(self):
        return self.__title
    
    @title.setter
    def title(self,title):
        self.__title = title

    @property
    def price(self):
        return self.__price
    
    @price.setter
    def price(self,price):
        self.__price = price

    @title.deleter
    def title(self):
        del self.__title

p1 = Product(101,"bottle",900)
print(p1.id)
print(p1.title)
print(p1.price)
p1.id = 102
p1.title = "glass"
p1.price = 2000
#del p1.title
print(p1.id)
print(p1.title)
print(p1.price)


