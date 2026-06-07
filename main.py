import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from Project.models.task import Task
from Project.services.storage import load_tasks, save_tasks
from Project.services.sheduler import validate_date, get_sorted_schedule

tasks=[]

choice=0

while True:
    try:
        print("="*30)
        print("1.Add new Task")
        print("2.View current shedule")
        print("3.Mark Task As Complete")
        print("4.View All Saved Tasks")
        print("5.Exit")
        print("="*30)

        choice=int(input("Enter Your Choice 1-5 : "))
        if choice<1 or choice>5:
            print("You Entered a Invalid Index\n")
    except:
        print("You Entered a invalid Number")    
    
    if choice==1:
        print("Adding a New Shedule ")
        title=input("Enter the Title of the Task").strip()
        description=input("Enter the Description of the Task").strip()
        while True:
                try:
                    priority = int(input("Enter Priority (1=High, 2=Med, 3=Low): "))
                    if priority in [1, 2, 3]:
                        break
                    print("Please enter only 1, 2, or 3.")
                except ValueError:
                    print("Invalid type! Priority must be an integer (1, 2, or 3).")
        while True:
                due_date = input("Enter Due Date (YYYY-MM-DD): ").strip()
                if validate_date(due_date):
                    break
                print("Invalid date or format! Try again.")    
        new_task = Task(title, description, priority, due_date)
        tasks.append(new_task)
        save_tasks(tasks)
        print(f"\nTask '{title}' safely Added To The Shedule")                

    elif(choice==2):
        print("\n--- Active Priority Schedule ---")
        sorted_tasks = get_sorted_schedule(tasks)
        if not sorted_tasks:
            print("No pending tasks! Good job.")
        else:
            for index, task in enumerate(sorted_tasks, start=1):
                print(f"{index}. [{task.due_date}] P{task.priority} | {task.title} - {task.description}")

    elif(choice==3):
        print("\n--- Complete a Task ---")
        active_tasks = [t for t in tasks if not t.is_completed]
        if not active_tasks:
            print("No active tasks to complete.")
            continue

        for index, task in enumerate(active_tasks, start=1):
            print(f"{index}. {task.title}")
            
        try:
            task_idx = int(input("Enter task number to complete: ")) - 1
            if 0 <= task_idx < len(active_tasks):
                    
                active_tasks[task_idx].mark_complete()
                save_tasks(tasks)
                print(f"\nTask marked complete!")
            else:
                print("Invalid task number selection.")
        except ValueError:
            print("Input must be a valid list position integer.")
    
    elif(choice==4):
        
        if not tasks:
            print("Database empty.")
        else:
            for t in tasks:
                status = " Done" if t.is_completed else " Pending"
                print(f"- {t.title} | Due: {t.due_date} | Status: {status}")
    else:
        print("Thank you Have a Good Day !!!!!!!!")
        break




        












