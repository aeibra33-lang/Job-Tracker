def get_value(item):
    while True:
        value=input(f"Enter {item}: ").strip()
        if not value:
            print(f"{item} can't be empty!!")
            continue
        elif value.replace(" ","").isalpha()==False:
            print("Invalid input!!")
            continue
        return value
    
def get_salary_value(item):
    while True:
        try:
            value=int(input(f"Enter {item}: ").strip())
        except ValueError:
            print("Invalid salary!!")
            continue
        if value<0:
            print("Salary can't be negative!!")
            continue
        return value
    
def get_candidate(all_jobs):
    if all_jobs:
        candidate= max(job["ID"]for job in all_jobs )+1
    else:
        candidate=1
    return candidate

       