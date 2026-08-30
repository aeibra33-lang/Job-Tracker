from validate import get_salary_value, get_value, get_candidate
import time
from save_load_files import save_file
def add_job(all_jobs):
    company= get_value("Company")     
    role=get_value("Role")
    location=get_value("Location")
    status=get_value("Status")
    salary=get_salary_value("Salary")
    candidate=get_candidate(all_jobs)        
    info= {"ID":candidate,"company":company,"role":role,"location":location,"salary":salary,"status":status}
    all_jobs.append(info)
    save_file(all_jobs)
    print("Adding Job. . .")
    time.sleep(1)
    print("Added")        