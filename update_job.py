from display_jobs import view_jobs
from validate import get_value, get_salary_value
from save_load_files import save_file
import time

def update_job(all_jobs):
        view_jobs(all_jobs) 
        while True:
                try:
                    user_id_choice=int(input("Enter job ID to update: "))
                except ValueError:
                    print("Invalid input!!")
                    continue
                if user_id_choice not in(job["ID"] for job in all_jobs):
                    print("ID doesn't exist!!")
                    continue
                else:        
                    for job in all_jobs:
                        if user_id_choice==job["ID"]:
                            print(f'\nYou choose:\nCompany: {job["company"]}(1)\nRole: {job["role"]}(2)\nStatus: {job["status"]}(3)\nLocation: {job["location"]}(4)\nSalary: {job["salary"]}(5)\n\n')
                            while True:    
                                try:
                                    user_field_choice=int(input("What fields you want to update (1,2,3,4,5)?: " ))  
                                except ValueError:
                                    print("Invalid field number entered!!")
                                    continue
                                if user_field_choice not in (1,2,3,4,5):
                                    print("choose number between (1-5)!!")
                                    continue
                                break
                            if user_field_choice==1:
                                print(f"Current Company: {job["company"]}")
                                new_value=get_value("Company")
                                job["company"]=new_value
                            elif user_field_choice==2:
                                print(f"Current Role: {job["role"]}")
                                new_value=get_value("Role")
                                job["role"]=new_value
                            elif user_field_choice==3:
                                print(f"Current Status: {job["status"]}")
                                new_value=get_value("Status")
                                job["status"]=new_value 
                            elif user_field_choice==5:
                                print(f"Current Salary: {job["salary"]}")
                                new_value=get_salary_value("Salary")
                                job["salary"]=(new_value)
                            elif user_field_choice==4:
                                print(f"Current Location: {job["location"]}")
                                new_value=get_value("Location")
                                job["location"]=new_value
                    save_file(all_jobs)  
                    print("Updating...")
                    time.sleep(1.2)
                    print("Job Updated")              
                break    