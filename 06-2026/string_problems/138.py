#138 Find all palindromic partitions of a string. S = "aab" ["a", "a", "b"], ["aa", "b"]

s = "aab"

result = []
stack = [(0, [])]

while stack:

    start, current = stack.pop()

    if start == len(s):
        result.append(current)
        continue

    for end in range(len(s), start, -1):

        part = s[start:end]

        if part == part[::-1]:
            stack.append((end, current + [part]))

print(result)