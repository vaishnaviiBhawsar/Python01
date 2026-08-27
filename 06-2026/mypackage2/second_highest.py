def second_highest(age_list):
    age_list = sorted(list(set(age_list)))
    return age_list[-2]