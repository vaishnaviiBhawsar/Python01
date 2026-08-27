def count_senior_employees(age_list):
    count = 0
    for age in age_list:
        if age >= 50:
            count+=1
    return count