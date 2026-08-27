#141 Implement Rabin-Karp algorithm for substring search. Text = "abcxabc", Pattern = "abc" 0, 4 (indices)

text = "abcxabc"
pattern = "abc"

m = len(pattern)
n = len(text)

for i in range(n - m + 1):

    pattern_hash = 0
    window_hash = 0

    for j in range(m):
        pattern_hash += ord(pattern[j])
        window_hash += ord(text[i + j])

    if pattern_hash == window_hash:

        match = True

        for j in range(m):
            if pattern[j] != text[i + j]:
                match = False
                break

        if match:
            print(i)