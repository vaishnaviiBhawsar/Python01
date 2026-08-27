def invoice(product_name,price,tax=18):
    final_amount = price + (price+tax / 100)

    print("\nInvoice")
    print("Product :", product_name)
    print("Price :", price)
    print("Tax :", tax, "%")
    print("Final Amount :", final_amount)