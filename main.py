import argparse
from rich.console import Console

from models.user import User
from models.project import Project
from models.task import Task
from utils.file_handler import load_data, save_data

console = Console()

USERS_FILE = "data/users.json"
PROJECTS_FILE = "data/projects.json"
TASKS_FILE = "data/tasks.json"


def add_user(args):
    users = load_data(USERS_FILE)

    try:
        user = User(args.name, args.email)
    except ValueError as error:
        console.print(f"[red]{error}[/red]")
        return

    users.append(user.to_dict())
    save_data(USERS_FILE, users)
    console.print(f"[green]User '{args.name}' added successfully.[/green]")


def list_users(_args):
    users = load_data(USERS_FILE)

    if not users:
        console.print("[yellow]No users found.[/yellow]")
        return

    for user in users:
        console.print(f"- {user['name']} ({user['email']})")


def add_project(args):
    projects = load_data(PROJECTS_FILE)
    project = Project(args.title, args.description, args.due_date, args.owner)

    projects.append(project.to_dict())
    save_data(PROJECTS_FILE, projects)

    console.print(f"[green]Project '{args.title}' added successfully.[/green]")


def list_projects(_args):
    projects = load_data(PROJECTS_FILE)

    if not projects:
        console.print("[yellow]No projects found.[/yellow]")
        return

    for project in projects:
        console.print(
            f"- {project['title']} | Owner: {project['owner']} | Due: {project['due_date']}"
        )


def add_task(args):
    tasks = load_data(TASKS_FILE)
    task = Task(args.title, args.assigned_to, args.project)

    tasks.append(task.to_dict())
    save_data(TASKS_FILE, tasks)

    console.print(f"[green]Task '{args.title}' added successfully.[/green]")


def list_tasks(_args):
    tasks = load_data(TASKS_FILE)

    if not tasks:
        console.print("[yellow]No tasks found.[/yellow]")
        return

    for task in tasks:
        console.print(
            f"- {task['title']} | Project: {task['project']} | Assigned to: {task['assigned_to']} | Status: {task['status']}"
        )


def complete_task(args):
    tasks = load_data(TASKS_FILE)

    for task in tasks:
        if task["title"].lower() == args.title.lower():
            task["status"] = "Complete"
            save_data(TASKS_FILE, tasks)
            console.print(f"[green]Task '{args.title}' marked as complete.[/green]")
            return

    console.print(f"[red]Task '{args.title}' not found.[/red]")


def build_parser():
    parser = argparse.ArgumentParser(description="Project Management CLI Tool")
    subparsers = parser.add_subparsers(dest="command")

    add_user_parser = subparsers.add_parser("add-user", help="Add a new user")
    add_user_parser.add_argument("--name", required=True)
    add_user_parser.add_argument("--email", required=True)
    add_user_parser.set_defaults(func=add_user)

    list_users_parser = subparsers.add_parser("list-users", help="List all users")
    list_users_parser.set_defaults(func=list_users)

    add_project_parser = subparsers.add_parser("add-project", help="Add a new project")
    add_project_parser.add_argument("--title", required=True)
    add_project_parser.add_argument("--description", required=True)
    add_project_parser.add_argument("--due-date", required=True)
    add_project_parser.add_argument("--owner", required=True)
    add_project_parser.set_defaults(func=add_project)

    list_projects_parser = subparsers.add_parser("list-projects", help="List all projects")
    list_projects_parser.set_defaults(func=list_projects)

    add_task_parser = subparsers.add_parser("add-task", help="Add a task")
    add_task_parser.add_argument("--title", required=True)
    add_task_parser.add_argument("--assigned-to", required=True)
    add_task_parser.add_argument("--project", required=True)
    add_task_parser.set_defaults(func=add_task)

    list_tasks_parser = subparsers.add_parser("list-tasks", help="List all tasks")
    list_tasks_parser.set_defaults(func=list_tasks)

    complete_task_parser = subparsers.add_parser("complete-task", help="Mark a task as complete")
    complete_task_parser.add_argument("--title", required=True)
    complete_task_parser.set_defaults(func=complete_task)

    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()

    if not hasattr(args, "func"):
        parser.print_help()
        return

    args.func(args)


if __name__ == "__main__":
    main()
