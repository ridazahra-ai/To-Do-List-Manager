class Task:

    def __init__(self, title, description, priority, completed=False):

        self.title = title
        self.description = description
        self.priority = priority
        self.completed = completed

    def to_dict(self):

        return {
            "title": self.title,
            "description": self.description,
            "priority": self.priority,
            "completed": self.completed
        }
    
    @classmethod
    def from_dict(cls, data):

        return cls(
            data["title"],
            data["description"],
            data["priority"],
            data["completed"]
        )
    
    def __str__(self):

        status = "Completed" if self.completed else "Pending"

        return (
            f"Title: {self.title}\n"
            f"Description: {self.description}\n"
            f"Priority: {self.priority}\n"
            f"Status: {status}"
        )
