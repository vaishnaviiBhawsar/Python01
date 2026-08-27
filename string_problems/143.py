#143 Check if a string is valid JSON format (basic check). S = '{\text{"key"}: \text{"value"}}' TRUE

s = '{"key":"value"}'

valid = True

if s[0] != '{' or s[-1] != '}':
    valid = False

if ':' not in s:
    valid = False

if s.count('"') < 4:
    valid = False

if valid:
    print("TRUE")
else:
    print("FALSE")