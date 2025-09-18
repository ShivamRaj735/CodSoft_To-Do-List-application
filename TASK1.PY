# To-Do List application

tasks = [] 

# TO SHOW TO-DO MENU LIST
def show_menu():
    print("TO-DO LIST MENU---")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Exit")

# FUNCTIONS TO VIEW TASKS IN To-Do List application
def view_tasks():
    if len(tasks) == 0:
        print("\nNo tasks available.")
    else:
        print("\nYour Tasks:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")

# FUNCTIONS TO ADD TASKS IN To-Do List application
def add_task():
    task = input("\nEnter your new task: ")
    tasks.append(task)
    print("Task added successfully!")

# FUNCTIONS TO UPDATE TASKS TASKS IN To-Do List application
def update_task():
    view_tasks()
    if len(tasks) == 0:
        return
    try:
        task_no = int(input("\nEnter the task number you want to update: "))
        if 1 <= task_no <= len(tasks):
            new_task = input("Enter the new task: ")
            tasks[task_no - 1] = new_task
            print(" Task updated successfully!")
        else:
            print(" Invalid task number.")
    except ValueError:
        print(" Please enter a valid number.")

# FUNCTIONS TO DELETE TASKS IN To-Do List application
def delete_task():
    view_tasks()
    if len(tasks) == 0:
        return
    try:
        task_no = int(input("\nEnter the task number you want to delete: "))
        if 1 <= task_no <= len(tasks):
            removed = tasks.pop(task_no - 1)
            print(f" Task '{removed}' deleted successfully!")
        else:
            print(" Invalid task number.")
    except ValueError:
        print(" Please enter a valid number.")



# SWITCH CASE TO PERFORM OPERATIONS
while True:
    show_menu()
    choice = input("\nEnter your choice (1-5): ")

    if choice == "1":
        view_tasks()
    elif choice == "2":
        add_task()
    elif choice == "3":
        update_task()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        print("Exiting... Thank you for using To-Do List App!")
        break
    else:
        print(" Invalid choice. Please select between 1-5.")
