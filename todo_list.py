import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("tasks.json")


def load_tasks():
    if DATA_FILE.exists():
        try:
            with DATA_FILE.open("r", encoding="utf-8") as file:
                data = json.load(file)
                return data if isinstance(data, list) else []
        except (json.JSONDecodeError, OSError):
            print("Saved data could not be read. Starting with an empty list.")
    return []


def save_tasks(tasks):
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4, ensure_ascii=False)


def show_tasks(tasks):
    if not tasks:
        print("\nNo tasks available. Add a task first.")
        return
    print("\n========== YOUR TO-DO LIST ==========")
    for number, task in enumerate(tasks, start=1):
        status = "Completed" if task["completed"] else "Pending"
        print(f'{number}. {task["title"]} [{status}]')
    print("=====================================")


def get_task_index(tasks, prompt):
    try:
        number = int(input(prompt).strip())
    except ValueError:
        print("Please enter a valid whole number.")
        return None
    if number < 1 or number > len(tasks):
        print(f"Enter a number from 1 to {len(tasks)}.")
        return None
    return number - 1


def add_task(tasks):
    title = input("Enter the task: ").strip()
    if not title:
        print("Task cannot be empty.")
        return
    tasks.append({"title": title, "completed": False})
    save_tasks(tasks)
    print("Task added successfully!")


def update_task(tasks):
    if not tasks:
        print("No tasks available to update.")
        return
    show_tasks(tasks)
    index = get_task_index(tasks, "Enter task number to update: ")
    if index is None:
        return
    title = input("Enter the new task name: ").strip()
    if not title:
        print("Task cannot be empty. Update cancelled.")
        return
    tasks[index]["title"] = title
    save_tasks(tasks)
    print("Task updated successfully!")


def delete_task(tasks):
    if not tasks:
        print("No tasks available to delete.")
        return
    show_tasks(tasks)
    index = get_task_index(tasks, "Enter task number to delete: ")
    if index is None:
        return
    removed = tasks.pop(index)
    save_tasks(tasks)
    print(f'Task "{removed["title"]}" deleted successfully!')


def mark_completed(tasks):
    if not tasks:
        print("No tasks available.")
        return
    show_tasks(tasks)
    index = get_task_index(tasks, "Enter task number to mark completed: ")
    if index is None:
        return
    tasks[index]["completed"] = True
    save_tasks(tasks)
    print("Task marked as completed!")


def main():
    tasks = load_tasks()
    while True:
        print("\n========== TO-DO LIST APPLICATION ==========")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task as Completed")
        print("6. Exit")
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            show_tasks(tasks)
        elif choice == "3":
            update_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            mark_completed(tasks)
        elif choice == "6":
            print("Tasks saved. Thank you for using the To-Do List!")
            break
        else:
            print("Invalid choice. Please select 1 to 6.")


if __name__ == "__main__":
    main()
