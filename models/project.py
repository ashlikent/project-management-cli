class Project:
    next_id = 1


    def __init__(self, name, user_id, due_date):
        self.id = Project.next_id
        Project.next_id += 1

        self.name = name
        self.user_id = user_id
        self.due_date = due_date
        self.task_ids = []

    def __str__(self):
        return f"Project ID: {self.id} | Name: {self.name}"
    

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "user_id": self.user_id,
            "due_date": self.due_date,
            "task_ids": self.task_ids

        }
    