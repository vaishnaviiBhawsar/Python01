#105 Find the longest valid parentheses substring. S = "()(())" 6


s = input("Enter parentheses string: ")

stack = [-1]
max_len = 0

for i in range(len(s)):

    if s[i] == '(':
        stack.append(i)

    else:
        stack.pop()

        if len(stack) == 0:
            stack.append(i)
        else:
            length = i - stack[-1]

            if length > max_len:
                max_len = length

print(max_len)