def is_prime(num):
    if num <= 1:
        return "Not a prime number"
  
    for i in range(2,num):
        if num % i == 0: 
           return "Not a prime number"
    return "Prime number"


