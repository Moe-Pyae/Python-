import os

FILE_NAME = 'under.txt'

class ToDoListError(Exception):
    pass

class TaskNotFoundError(ToDoListError):
    """Raised when task"""
    def __int__(self, message = "Invalid task number,please try again"):
        super().__init__(message)

def ensure():

    try:
        if not os.path.exists(FILE_NAME):
            with open(FILE_NAME, "w") as file:
                pass
    except IOError:
        print("Check your setting.")

def load():

    try:
        with open(FILE_NAME, "r") as file:
            tasks = [line.strip() for line in file]

            return tasks
    except PermissionError:
        print("PermissionError")

def save(tasks):
    with open(FILE_NAME, "w") as file:
        for task in tasks:
            file.write(task + '\n')

def display(tasks):
    if not tasks:
        print("\nNo tasks found.")

    else:
        print("\n To Do List ")
        for index,task in enumerate(tasks,1):
            print(f"{index}.{task}")

def add(tasks):
    new_task = input("\n Enter new task: ").strip()
    tasks.append(new_task)
    save(tasks)
    print("Added Successfully.")

def done(tasks):
    display(tasks)
    try:
        if not tasks:
            return

        task_num = int(input("Enter Complete task number: "))

        if (task_num < 1 or task_num > len(tasks)):
            raise TaskNotFoundError("Invalid Task nod,choose between the existing task.")

        tasks[task_num-1] = tasks[task_num-1] + "- Completed"

        save(tasks)
        print("Mark Completed.")
    except ValueError:
        print("Your value is invalid.")
    except TaskNotFoundError as e:
        print(e)

def delete(tasks):
    display(tasks)
    if not tasks:
        return

    task_num = int(input("Enter Complete task number: "))

    if (task_num < 1 or task_num > len(tasks)):
        print("Invalid number.")

    tasks.pop(task_num - 1)
    save(tasks)
    print("Deleted Successfully.")

def main():
    print("Welcome To Do List App!")
    ensure()
    task = load()

    while True:
        print("\n+++Menu List+++")
        print("View Task")
        print("Add Task")
        print("Complete Task")
        print("Delete Task")

        choice = input("Enter your choice: ")

        if choice == '1':
            display(task)
        elif choice == '2':
            add(task)
        elif choice == '3':
            done(task)
        elif choice == '4':
            delete(task)
        elif choice == '5':
            print("Exit App.Thanks.")
            break
        else:
            print("Invalid number.Try again.")

main()






    

    

    
   





