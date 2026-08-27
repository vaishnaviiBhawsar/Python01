def longest_name(name):
    name_list = name.split()
    longest = name_list[0]

    for name in name_list:
        if len(name) > len(longest):
            longest = name
    return longest 


