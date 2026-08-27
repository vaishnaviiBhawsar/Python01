'''2.

Validating Email Address and Handling Custom Exceptions

Write a program to validate an email address and display appropriate exceptions if any errors are encountered.
Create 3 custom exception classes as below
1. DotException
2. AtTheRateException
3. DomainException
A typical email address should include a '.' character, '@' character, and a valid domain name.
Valid domain names for practice include '.
Input format :'in', 'com', 'net', or 'biz
The first line of input contains the email to be validated.
Output format :
Print 'Valid email address' if the email address provided meets the criteria, or 'Invalid email address' along with the appropriate exception message.
 Display 'Invalid Dot usage', 'Invalid @ usage', or 'Invalid Domain' messages based on the email ID provided.
Refer to the sample output for reference.
Sample test cases :
Input 1 :
sample@gmail.com
Output 1 :
Valid email address
Input 2 :
sample@gmail.com.
Output 2 :
DotException: Invalid Dot usage
Invalid email address
Input 3 :
sample@g@mail.com
Output 3 :
AtTheRateException: Invalid @ usage
Invalid email address
Input 4 :
sample@gmail.con
Output 4 :
DomainException: Invalid Domain
Invalid email address
'''

class DotException(Exception):
    pass
class AtTheRateException(Exception):
    pass
class DomainException(Exception):
    pass

class Validator:
    def __init__(self,email):
        self.email = email 

    def validate(self):
        if self.email.count('.') != 1 or self.email.endswith('.'):
            raise DomainException("Invalid Dot usage")
        if self.email.count('@') != 1:
            raise AtTheRateException
        domain = self.email.split('.')[-1]
        if domain not in ['in', 'com', 'net' 'biz']:
            raise DomainException("Invalid Domain")
        print("Valid email address")

email = input("Enter email")
validator = Validator(email)

try:
    validator.validate()
except (DotException,AtTheRateException,DomainException):
    print(f"{type(e).__name__"}
