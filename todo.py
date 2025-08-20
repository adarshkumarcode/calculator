#for display menu.
def display_menu():
    print("---To_Do List Menu---")
    print("1. View Task")
    print("2. Add Task")
    print("3. Delete Task")
    print("4. Exit")
    print("---------------------")

# only for view tasks.
def view_tasks(tasks):
    if not tasks:
        print("\n No tasks available.")
    else:
        print("\n Your Tasks:")
        for i, tasks in enumerate(tasks, start=1):
            print(f"{i}.{tasks}")

# create or add tasks.
def add_task(tasks):
    task =input("\n Enter task: ")
    tasks.append(task)
    print("Task added successfully!")

# delete tasks.
def delete_task(tasks):
    view_tasks(tasks)
    if not tasks:
        try:
            choice = int(input("\n Enter task number to delete "))
            if 1 <= choice <= len(tasks):
                removed = tasks.pop(choice -1 )
                print(f"Deleted task: {removed}")
            else:
                print("Invalid task number.")
        except ValueError:
            print("please enter a valid number.")

# To-Do List Application
# This application allows users to manage a simple to-do list.
def main():
    tasks = []
    while True:
        display_menu()
        choice = input("\n choose an option (1-4): ")

        if choice =='1':
            view_tasks(tasks)
        elif choice == '2':
            add_task(tasks)
        elif choice == '3':
            delete_task(tasks)
        elif choice == '4':
            print("Exiting the To-Do list. Bye-Bye!")
            break
        else:
            print("Invalid choice,please try again.")

if __name__ == "__main__":
    main()