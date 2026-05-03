import json
import os
import sys

FILE_NAME = "tasks.json"

def load_tasks():
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except (json.JSONDecodeError, FileNotFoundError):
        return []
    
def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)

def add_task(title):
    tasks = load_tasks()

    new_id = 1 if not tasks else tasks[-1]["id"] + 1

    task = {
        "id": new_id,
        "title": title,
        "completed": False
    }

    tasks.append(task)
    save_tasks(tasks)

    print("Task added.")

def list_tasks():
    tasks = load_tasks()

    if not tasks:
        print("No tasks found")

    for task in tasks:
        status = "✓" if task["completed"] else "✗"
        print(f'{task["id"]}. [{status}] {task["title"]}')

def complete_task(task_id):
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            save_tasks(tasks)
            print("Task completed.")
            return

    print("Task not found.")

def delete_task(task_id):
    tasks= load_tasks()

    new_tasks = [task for task in tasks if task["id"] != task_id]

    save_tasks(new_tasks)
    print("Task deleted.")

def main():
    if len(sys.argv) < 2:
        print("Usage: add/list/complete/delete")
        return

    command = sys.argv[1]

    if command == "add":
        title = " ".join(sys.argv[2:])
        add_task(title)

    elif command == "list":
        list_tasks()

    elif command == "complete":
        complete_task(int(sys.argv[2]))

    elif command == "delete":
        delete_task(int(sys.argv[2]))

    else:
        print("Unknown command")

if __name__ == "__main__":
    main()