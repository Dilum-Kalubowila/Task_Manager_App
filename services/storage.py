import json
import os
from models.task import Task

DATA_FILE = "tasks.json"

def save_tasks(tasks: list):
    """Saves a list of Task objects to a JSON file."""
    try:
        
        dict_tasks = [task.to_dict() for task in tasks]
        
        with open(DATA_FILE, "w") as file:
            json.dump(dict_tasks, file, indent=4)
    except IOError as e:
        print(f"\nError saving data to disk: {e}")

def load_tasks() -> list:
    
    if not os.path.exists(DATA_FILE):
        return []  

    try:
        with open(DATA_FILE, "r") as file:
            dict_tasks = json.load(file)
            
            return [Task.from_dict(t) for t in dict_tasks]
    except (json.JSONDecodeError, FileNotFoundError):
        print("\nWarning: Task file corrupted or missing. Starting with a clean slate.")
        return []
    except Exception as e:
        print(f"\nUnexpected error loading data: {e}")
        return []