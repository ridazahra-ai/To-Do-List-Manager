import json
from task import Task

class Storage:

    def __init__(self):
        
        self.filename = "tasks.json"

    def save_tasks(self, tasks):

        data = []

        for task in tasks:
            data.append(task.to_dict())

        with open(self.filename, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    def load_tasks(self):
        
        try:
            with open(self.filename, "r", encoding="utf-8") as file:
                data = json.load(file)

            tasks = []

            for task_data in data:
                tasks.append(Task.from_dict(task_data))

            return tasks
        
        except (FileNotFoundError, json.JSONDecodeError):

            return []
