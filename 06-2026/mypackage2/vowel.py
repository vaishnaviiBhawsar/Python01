
def count_names_starting_with_vowel(names):
    vowel = "AEIOUaeiou"
    count = 0
    name_list = names.split()

    for name in name_list:
        if name[0] in vowel:
            count+=1
    return count