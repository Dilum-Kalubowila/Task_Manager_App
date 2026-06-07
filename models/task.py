class Task:

    def __init__(self,title,description,priority,due_date):
        self.title=title
        self.description=description
        self.priority=priority
        self.due_date=due_date
        self.is_completed=False
    
    def mark_complete(self):
        self.is_completed=True 
    
    def to_dict(self):
        
        return {
            "title": self.title,
            "description": self.description,
            "priority": self.priority,
            "due_date": self.due_date,
            "is_completed": self.is_completed
        }

    @classmethod
    def from_dict(cls, data: dict):
        
        task = cls(data['title'], data['description'], data['priority'], data['due_date'])
        task.is_completed = data['is_completed']
        return task