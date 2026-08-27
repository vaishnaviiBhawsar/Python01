#137 Find the length of the longest substring with at most k distinct characters. S = "eceba", k = 2 3 ("ece")

s = "eceba"
k = 2

max_len = 0

for i in range(len(s)):

    distinct = ""

    for j in range(i, len(s)):

        if s[j] not in distinct:
            distinct += s[j]

        if len(distinct) > k:
            break

        curr_len = j - i + 1

        if curr_len > max_len:
            max_len = curr_len

print(max_len)