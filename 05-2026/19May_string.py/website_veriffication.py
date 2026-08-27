'''
5. Website URL Verification System

A software company is developing an automated website registration
portal. Before saving a website address, the system must verify whether
the URL follows the required company format.

Conditions: - Must start with www - Must end with .com

Input: Enter website: www.amazon.com

Output: Valid Website '''

site = input("Enter website:")

if site[0]=='w' and site[1]=='w' and site[2]=='w':

    if site[-1]=='m' and site[-2]=='o' and site[-3]=='c' and site[-4]=='.':
         print("Valid Website")

    else:
        print("InValid Website")

else:
     print("InValid Website")