'''
1.
Email Username Validator

A company wants to check whether an employee email username is valid before creating an official account.

Conditions:
- Username should start with a letter
- Username can contain letters, digits, underscore (_)
- No spaces allowed
- Length should be between 5 and 12 characters

Input:
Enter username: ajay_123

Output:
Valid Username'''


name = input("Enter username:").lower()
f = 0

if name[0]>='a' and name[0]<='z' and len(name)>=5 and len(name)<=12:

     for i in name:

         if i>='a' and i<'z':

             continue

         elif i>='0' and i<='9':

             continue
            
         elif i=="_":

             continue
            
         else:
             f =1
             break

     if f==0:               
        print("valid username")
     else:
        print("valid username")              
 
else:
    print("invalid username")


