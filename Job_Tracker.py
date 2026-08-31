import sys
import time
from pathlib import Path
from display_jobs import view_jobs
from validate import get_value, get_salary_value
from save_load_files import load, save_file
from add_a_job import add_job
from search import search_job
from delete_job import delete_job
from update_job import update_job
all_jobs=[]
all_jobs=load()
while True: 
        print("-----------------------------------------")   
        print("\n1) Add a job\n""2) View jobs\n""3) Search for a job\n""4) Update job\n""5) Delete job\n""6) Exit\n")
        try:
            option=int(input("Choose a number: "))
        except ValueError:
           print("Please enter a valid number")
           continue
        if option not in(1,2,3,4,5,6):
            print("Enter a number between 1-6!!")
            continue
        if option==1:
            add_job(all_jobs)
        elif option==2:
            view_jobs(all_jobs) 
        elif option==3:
            search_job(all_jobs) 
        elif option==4:
            update_job(all_jobs) 
        elif option==5:
            delete_job(all_jobs) 
        elif option==6:
            print("Exiting...")
            time.sleep(1.2)
            sys.exit()          


 
    
      

                          






      

    
  
           







                        
             

   

                        
                        
                        
                
                        

                 
        

                

        
               

                                        
                      
                       
        
               
               

                                            
                                       
                                        
                                 
                                       
                                    
                                                                                       
                                        
                                    
                                        
                                        
                                         
                                    
                                         
                                        
                                        
                                    
                                    
                                  

            
               


    



        

                                        

                               
        




        

    

       

    

