def display_customer_profile(**kwargs):
    print("\n----- CUSTOMER PROFILE -----")
    for key, value in kwargs.items():
        print(f"{key} : {value}")

