my_tasks = []


def add_task(title):
    task_id = len(my_tasks) + 1
    task = {"id": task_id, "task": title, "done": False}
    my_tasks.append(task)
    print("\n  Task #" + str(task_id) + " added: " + title + "\n")


def view_tasks():
    print("\n=============================================")
    print("                TO-DO LIST")
    print("=============================================")

    if not my_tasks:
        print("  No tasks yet. Add one!\n")
        return

    for index, task in enumerate(my_tasks, start=1):
        if task["done"]:
            status = "Done"
        else:
            status = "Pending"
        print("  " + str(index) + ". " + task["task"] + " [" + status + "]")

    print("=============================================")
    print("  Total tasks: " + str(len(my_tasks)) + "\n")


def mark_done(task_number):
    if 1 <= task_number <= len(my_tasks):
        my_tasks[task_number - 1]["done"] = True
        print("\n  Task #" + str(task_number) + " marked as done!\n")
    else:
        print("\n  Invalid task number.\n")


def delete_task(task_number):
    if 1 <= task_number <= len(my_tasks):
        removed = my_tasks.pop(task_number - 1)
        print("\n  Deleted: " + removed["task"] + "\n")
    else:
        print("\n  Invalid task number.\n")


def show_menu():
    print("\n---------------------------------------------")
    print("             To-Do List Manager                  ")
    print("---------------------------------------------")
    print("  1. Add Task")
    print("  2. View All Tasks")
    print("  3. Mark Task as Done")
    print("  4. Delete Task")
    print("  5. Exit")
    print("---------------------------------------------")


def main():
    print("\n  Welcome to My To Do List Manager!")
    while True:
        show_menu()
        choice = input("  Enter your choice (1-5): ").strip()

        if choice == "1":
            title = input("  Enter task: ").strip()
            if title:
                add_task(title)
            else:
                print("\n  Task cannot be empty.\n")

        elif choice == "2":
            view_tasks()

        elif choice == "3":
            view_tasks()
            try:
                num = int(input("  Enter task number to mark done: "))
                mark_done(num)
            except ValueError:
                print("\n  Please enter a valid number.\n")

        elif choice == "4":
            view_tasks()
            try:
                num = int(input("  Enter task number to delete: "))
                delete_task(num)
            except ValueError:
                print("\n  Please enter a valid number.\n")

        elif choice == "5":
            print("\n  Till Next time ... Goodbye!\n")
            break

        else:
            print("\n  Invalid choice. Enter a number from 1 to 5.\n")

if __name__ == "__main__":
    main()