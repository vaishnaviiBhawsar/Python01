#127 Group words that are anagrams from an array of strings. Arr = ["eat", "tea", "tan", "ate", "nat"] [["eat", "tea", "ate"], ["tan", "nat"]]

arr = ["eat", "tea", "tan", "ate", "nat"]

visited = [False] * len(arr) #[False, False, False, False, False]

for i in range(len(arr)):
    if visited[i] == False:

        print("[", end="")
        print('"' + arr[i] + '"', end="")
        visited[i] = True

        for j in range(i + 1, len(arr)):
            if sorted(arr[i]) == sorted(arr[j]):
                print(', "' + arr[j] + '"', end="")
                visited[j] = True

        print("]")