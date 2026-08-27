
def find_second_highest_age(age_list):
    unique_ages = list(set(age_list))
    unique_ages.sort(reverse=True)
    return unique_ages[1]
