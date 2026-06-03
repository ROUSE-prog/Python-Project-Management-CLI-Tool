from models.person import Person


class User(Person):
    users = []

    def __init__(self, name, email):
        super().__init__(name)
        self.email = email
        self.projects = []
        User.users.append(self)

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        if "@" not in value or "." not in value:
            raise ValueError("Invalid email address.")
        self._email = value.strip()

    def add_project(self, project):
        self.projects.append(project)

    def to_dict(self):
        return {
            "name": self.name,
            "email": self.email,
            "projects": [project.title for project in self.projects],
        }

    def __repr__(self):
        return f"User(name={self.name}, email={self.email})"

    def __str__(self):
        return f"{self.name} <{self.email}>"
