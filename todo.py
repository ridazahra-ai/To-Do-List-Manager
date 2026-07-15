from task import Task

class Todo:

    def __init__(self):
        self.tasks = []

    def add_task(self, task):

        if self.search_task(task.title):
            return False

        self.tasks.append(task)
        return True
    
    def search_task(self, title):

        for existing_tasks in self.tasks:
            if existing_tasks.title.lower() == title.lower():
                return existing_tasks

        return None
    
    def update_task(self, title, new_title, new_description, new_priority):

        existing_task = self.search_task(title)

        if not existing_task:
            return False
        
        existing_task.title = new_title
        existing_task.description = new_description
        existing_task.priority = new_priority

        return True
    
    def delete_task(self, title):

        task = self.search_task(title)

        if task:
            self.tasks.remove(task)
            return True
        else:
            return False
        
    def complete_task(self, title):

        existing_task = self.search_task(title)

        if existing_task and not existing_task.completed:
            existing_task.completed = True
            return True

        return False
        
    def display_tasks(self):

        return self.tasks
