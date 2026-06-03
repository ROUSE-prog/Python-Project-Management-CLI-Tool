from models.project import Project
from models.task import Task


def test_project_creation():
    project = Project("CLI App", "Build a project management CLI", "2026-06-10", "Steven")

    assert project.title == "CLI App"
    assert project.owner == "Steven"


def test_add_task_to_project():
    project = Project("CLI App", "Build app", "2026-06-10", "Steven")
    task = Task("Write tests", "Steven", "CLI App")

    project.add_task(task)

    assert len(project.tasks) == 1
    assert project.tasks[0].title == "Write tests"
