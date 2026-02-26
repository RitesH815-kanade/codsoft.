import os

FILE_NAME = "tasks.txt"

# Load tasks from file
def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return [line.strip() for line in file.readlines()]
    return []

# Save tasks to file
def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        for task in tasks:
            file.write(task + "\n")

# Show tasks
def show_tasks(tasks):
    if not tasks:
        print("\nNo tasks available.")
    else:
        print("\nYour To-Do List:")
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")

# Main Program
def main():
    tasks = load_tasks()

    while True:
        print("\n===== TO-DO LIST =====")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task as Completed")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            show_tasks(tasks)

        elif choice == "2":
            new_task = input("Enter new task: ")
            tasks.append("[ ] " + new_task)
            save_tasks(tasks)
            print("Task added successfully!")

        elif choice == "3":
            show_tasks(tasks)
            num = int(input("Enter task number to update: "))
            if 1 <= num <= len(tasks):
                updated = input("Enter updated task: ")
                tasks[num - 1] = "[ ] " + updated
                save_tasks(tasks)
                print("Task updated successfully!")
            else:
                print("Invalid task number.")

        elif choice == "4":
            show_tasks(tasks)
            num = int(input("Enter task number to delete: "))
            if 1 <= num <= len(tasks):
                tasks.pop(num - 1)
                save_tasks(tasks)
                print("Task deleted successfully!")
            else:
                print("Invalid task number.")

        elif choice == "5":
            show_tasks(tasks)
            num = int(input("Enter task number to mark as completed: "))
            if 1 <= num <= len(tasks):
                tasks[num - 1] = tasks[num - 1].replace("[ ]", "[✔]")
                save_tasks(tasks)
                print("Task marked as completed!")
            else:
                print("Invalid task number.")

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
