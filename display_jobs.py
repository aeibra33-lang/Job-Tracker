def view_jobs(all_jobs):
        if all_jobs==[]:
            print("You don't have any saved jobs!!")
        else:
            for job in all_jobs:
                print(f'============\nID: {job["ID"]}\nCompany: {job["company"]}\nRole: {job["role"]}\nStatus: {job["status"]}\nSalary:{job["salary"]}$\nLocation: {job["location"]}\n============') 
        


