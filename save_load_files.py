import json
from pathlib import Path
path=Path("Job Tracker/data.json")

def save_file(all_jobs):
    with open(path,"w") as file:
        json.dump(all_jobs,file,indent=2)  

def load():
    all_jobs=[]
    if path.exists():
        try:
            with open(path,"r") as file:
                content=json.load(file) 
                all_jobs=content
        except json.JSONDecodeError:
         print("File might be corrupted!!")            
    else:
        with open(path,"w") as file:
            file.write(f"{[]}")
            all_jobs=[]
    return all_jobs                 

