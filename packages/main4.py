from que4 import customer , product, profile , invoice , bill 

while True:

   print("""    
    1. Customer Registration
    2. Product Information
    3. Generate Invoice
    4. Add Multiple Products
    5. Display Customer Profile
    6. Exit""")        

   choice = int(input("Enter choice"))

   match choice:
       

       case 1:
          name = input("Enter Name :")
          email= input("Enter Email id :")
          mobile = input("Enter Mobile no:")
          print("Customer Registered Successfully")

          customer.customer(name,email,mobile)

       case 2:
          pname = input("Enter Product Name :")
          price = input("Enter Price :")
          category= input("Enter Category:")
 
          print(" Details Displayed Successfully")
          product.product(
              name  = pname,
              price = price,
              category = category
          )
       case 3:
          pname = input("Enter Product Name :")
          price = float(input("Enter price :")) 
       
          print("Invoice Generated Successfully")
          invoice.invoice(pname,price)             

       case 4:
           
         n = int(input("Enter Number of Products : "))

         prices = []

         for i in range(1, n + 1):
                p = float(input(f"Enter Price {i} : "))
                prices.append(p)

         print("Total Bill Amount =", bill.total_bill(*prices))

       case 5:
            print("Choice 5 - Display Customer Profile")

            name = input("Enter Name: ")
            city = input("Enter City: ")
            email = input("Enter Email: ")
            mobile = input("Enter Mobile: ")
            membership = input("Enter Membership Type: ")

            profile.display_customer_profile(
                   Name=name,
                   City=city,
                   Email=email,
                   Mobile=mobile,
                   Membership_Type=membership
            )                                 
       case 6:
            print("Thank You. Program Terminated.")
            break

       case _:
            print("Invalid Choice")
            