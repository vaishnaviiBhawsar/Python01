
def remove_duplicate_ages(age_list):
    unique = []
    for age in age_list:
        if age not in unique:
            unique.append(age)
    return unique