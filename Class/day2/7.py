class Triangle:
    def __init__(self,height,base):
        self.__height = height
        self.__base = base
        
    @property
    def height (self):
        return self.__height
    
    
    