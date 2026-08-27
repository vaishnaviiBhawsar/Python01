#131 Check if a string is a valid email address. S = "test@example.com" TRUE
s = input("Enter email: ")

if '@' in s and '.' in s:
    
    at = s.index('@')
    
    if at > 0 and at < len(s)-1 and '.' in s[at+1:]:
        print("True")
    else:
        print("False")

else:
    print("False")