#128 Check if a string follows a given pattern. Pattern = "abba", S = "dog cat cat dog" TRUE

pattern = input("Enter pattern: ")
s = input("Enter string: ")

words = s.split()


if len(pattern) != len(words):
    print("FALSE")
else:
    p = ""
    w = ""
    valid = True

    for i in range(len(pattern)):
        found = False

        for j in range(len(p)):
            if p[j] == pattern[i]:
                found = True

                if w[j] != words[i]:
                    valid = False

        if not found:
            for k in range(len(w)):
                if w[k] == words[i]:
                    valid = False

            p += pattern[i]
            w += words[i]

    if valid:
        print("TRUE")
    else:
        print("FALSE")