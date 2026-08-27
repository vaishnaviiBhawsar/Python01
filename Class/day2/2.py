class Bankbalance:

    def __init__(self,balance):
        self.__balance = balance

    def get_balance(self):
        return self.__balance
    
    def set_balance(self,balance):
        self.__balance = balance

    def deposit(self,amount):
        self.__balance+= amount
    
    def withdraw(self,amount):
        if amount<self.__balance:
            self.__balance-= amount
        else:
            "Insufficient balance"

b1 = Bankbalance(10000)
print(b1.get_balance())
b1.deposit(5000)
print(b1.get_balance())
b1.withdraw(2000)
print(b1.get_balance())