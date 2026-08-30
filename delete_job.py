from display_jobs import view_jobs
import time
from save_load_files import save_file
def delete_job(all_jobs):
        view_jobs(all_jobs)
        while True:
                try:
                    user_deletion_choice=int(input("Enter job ID to continue: "))
                except ValueError:
                    print("Enter valid ID!!")
                    continue
                if user_deletion_choice not in(job["ID"] for job in all_jobs):
                    print("ID doesn't exist!!")
                    continue
                else:
                    print("Deleting...")
                    time.sleep(2)
                    all_jobs[:]= [job for job in all_jobs if job["ID"]!=user_deletion_choice]
                    save_file(all_jobs)
                    print("Job Deleted succesfully")        
                break  
        