import pytest
from models.task import Task


def test_complete_task():
    task = Task("Fix Bug", "Steven", "CLI App")
    task.complete_task()

    assert task.status == "Complete"


def test_invalid_status_raises_error():
    task = Task("Fix Bug", "Steven", "CLI App")

    with pytest.raises(ValueError):
        task.status = "Almost Done"
