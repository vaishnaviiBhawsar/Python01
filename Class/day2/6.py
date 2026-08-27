class Book:
    def __init__(self,num,title,author):
        self.__num = num
        self.__title = title
        self.__author = author

    @property
    def num(self):
        return self.__num
    
    @property
    def title(self):
        return self.__title
    
    @title.setter
    def title(self,title):
        self.__title = title

    @property
    def author(self):
        return self.__author
    
    @author.setter
    def author(self,author):
        self.__author

b1 = Book(12,"Biology","Dennis")
print(b1.num)
print(b1.title)
print(b1.author)
b1.title="maths"
print(b1.title)``