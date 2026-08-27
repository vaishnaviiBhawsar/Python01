class Counter:
    def __init__(self):
        self.count=0

    def increment(self):
        self.count+=1

    def decrement(self):
        self.count-=1

    def get(self):
        return self.count
    
obj = Counter()
obj.increment()
obj.increment()
print(obj.get())
obj.decrement()
print(obj.get())