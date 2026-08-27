'''1.

Problem Statement


Teena's retail store has implemented a Loyalty Points System to reward customers based on their spending. The program includes two classes:

 Customer and PremiumCustomer.


For regular customers: Loyalty points = amount spent / 10

For premium customers: Loyalty points = 2 * (amount spent / 10)


Calculate and display the loyal points received by the customers using an overridden method calculateLoyaltyPoints.

Input format :

The first line of input consists of an integer representing the amount spent by the customer.

The second line consists of premium customer status (a string) - "yes" if the customer is a premium customer, "no" if they are not.

Output format :

The output displays the loyalty points earned based on the amount spent.


Refer to the sample output for formatting specifications.

Code constraints :

1 ≤ amount ≤ 10,000

Sample test cases :

Input 1 :

50

yes

Output 1 :

10

Input 2 :

40

no
'''
 
class Customer:
    def __init__(self,amount_spent):
        self.amount_spent = amount_spent

    def calculateLoyaltyPoints(self):
        return self.amount_spent // 10


class Premium(Customer):
    def __init__(self,amount_spent):
        self.amount_spent = amount_spent

    def calculateLoyaltyPoints(self):
        loyalty =  2 * (self.amount_spent // 10)
        return loyalty
    
amount = int(input("Enter spent amount: "))
status = input("Enter status premium yes/no: ")


if status == "yes":
    obj = Premium(amount)
    result = obj.calculateLoyaltyPoints()

else:
    obj = Customer(amount)
    result = obj.calculateLoyaltyPoints()

print(result)