import os

FILE_NAME = 'tasks_todo.txt'

def ensure_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, 'w') as file:
            pass

def load_tasks():
    with open(FILE_NAME, "r") as file:
        tasks = [line.strip() for line in file]
        
    return tasks

def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        for task in tasks:
            file.write(task + "\n")


def display_tasks(tasks):
    if not tasks:
        print("\nNo tasks found.")
    else:
        print("\n To Do List:")
        for idx, task in enumerate(tasks, 1):
            print(f"{idx}. {task}")

def add_task(tasks):
    new_task = input("Enter the task to add: ").strip()
    tasks.append(new_task)
    save_tasks(tasks)
    print("Added successfully.")


def mark_task(tasks):
    display_tasks(tasks)
    if not tasks:
        return

    task_num = int(input("Enter the task number to mark as completed: "))
    
    if task_num < 1 or task_num > len(tasks):
        print("Invalid task number. Please try again.")
        return

    tasks[task_num-1] = tasks[task_num - 1]+ " - Completed "
    save_tasks(tasks)
    print("Task marked as completed.")


def delete_tasks(tasks):
    display_tasks(tasks)
    if not tasks:
        return

    task_num = int(input("Enter the task number to delete: "))
    if task_num < 1 or task_num > len(tasks):
        print("Invalid task no")

    tasks.pop(task_num - 1)
    save_tasks(tasks)
    print("Task Delete")


def main():
    print("Welcome to the To-Do List App!")
    ensure_file()
    tasks = load_tasks()

    while True:
        print("\n+++++Menu+++++")
        print("1. View tasks")
        print("2. Add a task")
        print("3. Mark a task")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Enter your choice:")
        if choice == '1':
            display_tasks(tasks)
        elif choice == '2':
            add_task(tasks)
        elif choice == '3':
            mark_task(tasks)
        elif choice == '4':
            delete_tasks(tasks)
        elif choice == '5':
            print("Exiting the app. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


main()