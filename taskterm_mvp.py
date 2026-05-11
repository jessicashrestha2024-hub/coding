import json
import os
from datetime import datetime

DATA_FILE = "tasks.json"

# -----------------------------
# Helper Functions
# -----------------------------

def load_tasks():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_tasks(tasks):
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=4)

def print_task(task, index):
    print(f"\nTask #{index}")
    print(f"Title: {task['title']}")
    print(f"Description: {task['description']}")
    print(f"Priority: {task['priority']}")
    print(f"Category: {task['category']}")
    print(f"Due Date: {task['due_date']}")


# -----------------------------
# CRUD OPERATIONS
# -----------------------------

def add_task():
    print("\n--- Add New Task ---")
    title = input("Title: ")
    description = input("Description: ")
    priority = input("Priority (Low/Medium/High): ")
    category = input("Category (School/Coding/Personal): ")
    due_date = input("Due Date (YYYY-MM-DD): ")

    task = {
        "title": title,
        "description": description,
        "priority": priority,
        "category": category,
        "due_date": due_date
    }

    tasks = load_tasks()
    tasks.append(task)
    save_tasks(tasks)
    print("Task added successfully!")


def view_tasks():
    print("\n--- All Tasks ---")
    tasks = load_tasks()
    if not tasks:
        print("No tasks found.")
        return

    for i, task in enumerate(tasks):
        print_task(task, i)


def update_task():
    tasks = load_tasks()
    if not tasks:
        print("No tasks to update.")
        return

    view_tasks()
    try:
        index = int(input("\nEnter task number to update: "))
        if index < 0 or index >= len(tasks):
            print("Invalid task number.")
            return
    except ValueError:
        print("Invalid input.")
        return

    print("\nLeave field empty to keep current value.")

    task = tasks[index]
    new_title = input(f"Title ({task['title']}): ") or task['title']
    new_desc = input(f"Description ({task['description']}): ") or task['description']
    new_priority = input(f"Priority ({task['priority']}): ") or task['priority']
    new_category = input(f"Category ({task['category']}): ") or task['category']
    new_due = input(f"Due Date ({task['due_date']}): ") or task['due_date']

    tasks[index] = {
        "title": new_title,
        "description": new_desc,
        "priority": new_priority,
        "category": new_category,
        "due_date": new_due
    }

    save_tasks(tasks)
    print("Task updated successfully!")


def delete_task():
    tasks = load_tasks()
    if not tasks:
        print("No tasks to delete.")
        return

    view_tasks()
    try:
        index = int(input("\nEnter task number to delete: "))
        if index < 0 or index >= len(tasks):
            print("Invalid task number.")
            return
    except ValueError:
        print("Invalid input.")
        return

    tasks.pop(index)
    save_tasks(tasks)
    print("Task deleted successfully!")


# -----------------------------
# FILTERING & SORTING
# -----------------------------

def filter_tasks():
    tasks = load_tasks()
    if not tasks:
        print("No tasks to filter.")
        return

    print("\nFilter by:")
    print("1. Priority")
    print("2. Category")
    choice = input("Choose option: ")

    if choice == "1":
        p = input("Enter priority (Low/Medium/High): ")
        filtered = [t for t in tasks if t["priority"].lower() == p.lower()]
    elif choice == "2":
        c = input("Enter category (School/Coding/Personal): ")
        filtered = [t for t in tasks if t["category"].lower() == c.lower()]
    else:
        print("Invalid choice.")
        return

    if not filtered:
        print("No matching tasks found.")
        return

    for i, task in enumerate(filtered):
        print_task(task, i)


def sort_tasks():
    tasks = load_tasks()
    if not tasks:
        print("No tasks to sort.")
        return

    try:
        tasks.sort(key=lambda t: datetime.strptime(t["due_date"], "%Y-%m-%d"))
    except ValueError:
        print("Error: One or more tasks have invalid date format.")
        return

    print("\n--- Tasks Sorted by Due Date ---")
    for i, task in enumerate(tasks):
        print_task(task, i)


# -----------------------------
# MAIN MENU
# -----------------------------

def main():
    while True:
        print("\n===== TaskTerm Menu =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Filter Tasks")
        print("6. Sort Tasks")
        print("7. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            update_task()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            filter_tasks()
        elif choice == "6":
            sort_tasks()
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()


#Comment:
# Portions of this code were developed with the assistance of Microsoft Copilot.
# AI was used to help generate initial function structures and improve clarity.
# All logic, debugging, testing, and final implementation were completed by the student.
#Credit: 5/10