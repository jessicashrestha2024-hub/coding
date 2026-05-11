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
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        print("Warning: Could not read tasks file. Starting with empty list.")
        return []

def save_tasks(tasks):
    try:
        with open(DATA_FILE, "w") as f:
            json.dump(tasks, f, indent=4)
    except IOError:
        print("Error: Could not save tasks.")

def print_task(task, index):
    print(f"\nTask #{index}")
    print(f"Title      : {task['title']}")
    print(f"Description: {task['description']}")
    print(f"Priority   : {task['priority']}")
    print(f"Category   : {task['category']}")
    print(f"Due Date   : {task['due_date']}")

def input_non_empty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input cannot be empty. Please try again.")

def input_priority(prompt="Priority (Low/Medium/High): "):
    valid = ["low", "medium", "high"]
    while True:
        p = input(prompt).strip()
        if p.lower() in valid:
            return p.capitalize()
        print("Invalid priority. Choose Low, Medium, or High.")

def input_category(prompt="Category (School/Coding/Personal): "):
    valid = ["school", "coding", "personal"]
    while True:
        c = input(prompt).strip()
        if c.lower() in valid:
            return c.capitalize()
        print("Invalid category. Choose School, Coding, or Personal.")

def input_date(prompt="Due Date (YYYY-MM-DD): "):
    while True:
        d = input(prompt).strip()
        try:
            datetime.strptime(d, "%Y-%m-%d")
            return d
        except ValueError:
            print("Invalid date format. Use YYYY-MM-DD.")

def input_optional_date(prompt, current_value):
    value = input(f"{prompt} ({current_value}): ").strip()
    if not value:
        return current_value
    try:
        datetime.strptime(value, "%Y-%m-%d")
        return value
    except ValueError:
        print("Invalid date format. Keeping previous value.")
        return current_value

def choose_task_index(tasks, action_name):
    if not tasks:
        print(f"No tasks to {action_name}.")
        return None
    view_tasks(show_index=True)
    try:
        index = int(input(f"\nEnter task number to {action_name}: "))
        if 0 <= index < len(tasks):
            return index
        print("Invalid task number.")
        return None
    except ValueError:
        print("Invalid input. Please enter a number.")
        return None


# -----------------------------
# CRUD OPERATIONS
# -----------------------------

def add_task():
    print("\n--- Add New Task ---")
    title = input_non_empty("Title: ")
    description = input("Description: ")
    priority = input_priority()
    category = input_category()
    due_date = input_date()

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


def view_tasks(show_index=False):
    print("\n--- All Tasks ---")
    tasks = load_tasks()
    if not tasks:
        print("No tasks found.")
        return

    for i, task in enumerate(tasks):
        idx = i if show_index else i
        print_task(task, idx)


def update_task():
    tasks = load_tasks()
    index = choose_task_index(tasks, "update")
    if index is None:
        return

    print("\nLeave field empty to keep current value.")
    task = tasks[index]

    new_title = input(f"Title ({task['title']}): ").strip() or task['title']
    new_desc = input(f"Description ({task['description']}): ").strip() or task['description']

    new_priority = input(f"Priority ({task['priority']}): ").strip()
    if new_priority:
        if new_priority.lower() in ["low", "medium", "high"]:
            new_priority = new_priority.capitalize()
        else:
            print("Invalid priority. Keeping previous value.")
            new_priority = task['priority']
    else:
        new_priority = task['priority']

    new_category = input(f"Category ({task['category']}): ").strip()
    if new_category:
        if new_category.lower() in ["school", "coding", "personal"]:
            new_category = new_category.capitalize()
        else:
            print("Invalid category. Keeping previous value.")
            new_category = task['category']
    else:
        new_category = task['category']

    new_due = input_optional_date("Due Date", task['due_date'])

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
    index = choose_task_index(tasks, "delete")
    if index is None:
        return

    confirm = input(f"Are you sure you want to delete task #{index}? (y/n): ").strip().lower()
    if confirm == "y":
        tasks.pop(index)
        save_tasks(tasks)
        print("Task deleted successfully!")
    else:
        print("Delete cancelled.")


# -----------------------------
# FILTERING & SORTING
# -----------------------------

def filter_tasks():
    tasks = load_tasks()
    if not tasks:
        print("No tasks to filter.")
        return

    print("\n--- Filter Options ---")
    print("1. By Priority")
    print("2. By Category")
    print("3. By Priority and Category")
    print("4. By Due Date Range")
    choice = input("Choose option: ").strip()

    filtered = []

    if choice == "1":
        p = input_priority()
        filtered = [t for t in tasks if t["priority"].lower() == p.lower()]
    elif choice == "2":
        c = input_category()
        filtered = [t for t in tasks if t["category"].lower() == c.lower()]
    elif choice == "3":
        p = input_priority()
        c = input_category()
        filtered = [
            t for t in tasks
            if t["priority"].lower() == p.lower() and t["category"].lower() == c.lower()
        ]
    elif choice == "4":
        print("Enter start and end dates for range.")
        start = input_date("Start Date (YYYY-MM-DD): ")
        end = input_date("End Date (YYYY-MM-DD): ")
        start_dt = datetime.strptime(start, "%Y-%m-%d")
        end_dt = datetime.strptime(end, "%Y-%m-%d")
        filtered = []
        for t in tasks:
            try:
                d = datetime.strptime(t["due_date"], "%Y-%m-%d")
                if start_dt <= d <= end_dt:
                    filtered.append(t)
            except ValueError:
                continue
    else:
        print("Invalid choice.")
        return

    if not filtered:
        print("No matching tasks found.")
        return

    print("\n--- Filtered Tasks ---")
    for i, task in enumerate(filtered):
        print_task(task, i)


def sort_tasks():
    tasks = load_tasks()
    if not tasks:
        print("No tasks to sort.")
        return

    try:
        tasks_sorted = sorted(
            tasks,
            key=lambda t: datetime.strptime(t["due_date"], "%Y-%m-%d")
        )
    except ValueError:
        print("Error: One or more tasks have invalid date format.")
        return

    print("\n--- Tasks Sorted by Due Date ---")
    for i, task in enumerate(tasks_sorted):
        print_task(task, i)


# -----------------------------
# MAIN MENU
# -----------------------------

def main():
    while True:
        print("\n===== TaskTerm Menu (Enhanced) =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Filter Tasks")
        print("6. Sort Tasks")
        print("7. Exit")

        choice = input("Choose an option: ").strip()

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

#comment:
# Microsoft Copilot was used to assist with refining validation logic,
# improving error handling, and enhancing code readability.
# All feature decisions, testing, and final implementation were completed by the student.
#credit: 5/10