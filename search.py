def search_for_and_disply_job(user_input,all_jobs):
    is_here=False
    for job in all_jobs:
        if (user_input in job["company"].lower() or
            user_input in job["role"].lower() or 
            user_input in job["location"].lower() or
            user_input in job["status"].lower()):
            is_here=True
            print(f"Company: {job["company"]} | Role: {job["role"]} | Location: {job["location"]} | Status: {job["status"]} | Salary: {job["salary"]}")
    if is_here==False:
            print("No matching results!!")

def search_job(all_jobs):
        while True:
            search_key_word=input("Search here(type 'return' to get back to main menu): ").replace(" ","").strip().lower()
            if search_key_word=="return":
                break
            elif not search_key_word:
                print("Search can't be empty!")
                continue
            else:
                search_for_and_disply_job(search_key_word,all_jobs)
                continue

            
            
                