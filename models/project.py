class Project:
    project_count = 0

    def __init__(self, title, description, due_date, owner):
        self.title = title
        self.description = description
        self.due_date = due_date
        self.owner = owner
        self.tasks = []

        Project.project_count += 1
        self.id = Project.project_count

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        if not value or not value.strip():
            raise ValueError("Project title cannot be empty.")
        self._title = value.strip()

    def add_task(self, task):
        self.tasks.append(task)

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "owner": self.owner,
            "tasks": [task.title for task in self.tasks],
        }

    def __repr__(self):
        return f"Project(title={self.title}, owner={self.owner})"

    def __str__(self):
        return self.title
