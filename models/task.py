class Task:
    next_id = 1


    def __init__(self, title, project_id):
        self.id = Task.next_id
        Task.next_id += 1

        self.title = title
        self.project_id = project_id
        self.completed = False

    def __str__(self):
        return f"Task ID: {self.id} | Title: {self.title}"
    

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "project_id": self.project_id,
            "completed": self.completed
        }
