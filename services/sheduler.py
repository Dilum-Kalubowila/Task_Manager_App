from datetime import datetime

def validate_date(date_string: str) -> bool:
    
    try:
        datetime.strptime(date_string, "%Y-%m-%d")
        return True
    except ValueError:
        return False

def get_sorted_schedule(tasks: list) -> list:
    
    
    active_tasks = [task for task in tasks if not task.is_completed]
    active_tasks.sort(key=lambda task: (task.priority, task.due_date))
    
    return active_tasks