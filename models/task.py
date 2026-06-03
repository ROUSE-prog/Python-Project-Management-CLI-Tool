class Task:
    VALID_STATUSES = ["Incomplete", "Complete"]

    def __init__(self, title, assigned_to, project):
        self.title = title
        self.assigned_to = assigned_to
        self.project = project
        self.status = "Incomplete"

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        if value not in self.VALID_STATUSES:
            raise ValueError("Status must be either 'Incomplete' or 'Complete'.")
        self._status = value

    def complete_task(self):
        self.status = "Complete"

    def to_dict(self):
        return {
            "title": self.title,
            "assigned_to": self.assigned_to,
            "project": self.project,
            "status": self.status,
        }

    def __repr__(self):
        return f"Task(title={self.title}, status={self.status})"

    def __str__(self):
        return f"{self.title} - {self.status}"
