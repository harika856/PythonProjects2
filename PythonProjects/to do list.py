todo_list = []


def show_menu():
    print("\n=== TO-DO LIST MENU ===")
    print("1. Add a Task")
    print("2. View All Tasks")
    print("3. Exit")


def add_task():
    task = input("Enter a task: ")
    todo_list.append(task)
    print(f"Task '{task}' added successfully!")


def view_tasks():
    print("\n=== Your Tasks ===")
    if len(todo_list) == 0:
        print("No tasks found.")
    else:
        for i in range(len(todo_list)):
            print(f"{i + 1}. {todo_list[i]}")


while True:
    show_menu()
    choice = input("Choose an option (1/2/3): ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        print("Goodbye! Have a nice day!")
        break
    else:
        print("Invalid choice! Please enter 1, 2, or 3.")
