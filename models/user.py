class User:
    next_id = 1


    def __init__(self, name, email):
        self.id = User.next_id
        User.next_id += 1

        self.name = name
        self._email = email
        self.project_ids = []

    def __str__(self):
        return f"User ID: {self.id} | Name: {self.name}"
    
    @property
    def email(self):
        return self._email
    
    @email.setter
    def email(self, value):
        if "@" in value:
            self._email = value
        else:
            raise ValueError("Invalid email.")
        

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "project_ids": self.project_ids
        }
        