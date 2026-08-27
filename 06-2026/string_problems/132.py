#132 Check if a string is a valid IP address. S = "192.168.1.1" TRUE
s = input("Enter IP Address: ")

parts = s.split('.')

valid = True

if len(parts) != 4:
    valid = False
else:
    for part in parts:
        if not part.isdigit():
            valid = False
            break

        num = int(part)

        if num < 0 or num > 255:
            valid = False
            break

if valid:
    print("TRUE")
else:
    print("FALSE")