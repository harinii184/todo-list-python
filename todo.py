import os

FILE_NAME = "tasks.txt"

def load_tasks():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as f:
        return [line.strip() for line in f.readlines()]

def save_tasks(tasks):
    with open(FILE_NAME, "w") as f:
        for task in tasks:
            f.write(task + "\n")

def add_task():
    task = input("Enter new task: ")
    tasks = load_tasks()
    tasks.append(task + " | Pending")
    save_tasks(tasks)
    print("Task added!\n")

def view_tasks():
    tasks = load_tasks()
    if not tasks:
        print("No tasks found.\n")
        return
    print("\n--- Your Tasks ---")
    for i, task in enumerate(tasks, start=1):
        print(f"{i}. {task}")
    print()

def mark_complete():
    tasks = load_tasks()
    view_tasks()
    if not tasks:
        return
    num = int(input("Enter task number to mark complete: "))
    if 1 <= num <= len(tasks):
        task_name = tasks[num-1].split(" | ")[0]
        tasks[num-1] = task_name + " | Completed"
        save_tasks(tasks)
        print("Task marked as complete!\n")
    else:
        print("Invalid task number.\n")

def delete_task():
    tasks = load_tasks()
    view_tasks()
    if not tasks:
        return
    num = int(input("Enter task number to delete: "))
    if 1 <= num <= len(tasks):
        tasks.pop(num-1)
        save_tasks(tasks)
        print("Task deleted!\n")
    else:
        print("Invalid task number.\n")

def main():
    while True:
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task Complete")
        print("4. Delete Task")
        print("5. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            mark_complete()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.\n")

if __name__ == "__main__":
    main()