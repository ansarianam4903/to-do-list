# To-Do List Application
# Program to add, view and delete tasks.

tasks = []   # Store all tasks

def show_tasks():
    if not tasks:
        print("No task available. ")
    else:
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")   # Display task with number

# Main Menu
while True:
    print("\n==== TO-DO LIST ====")
    print("1. Add Task")
    print("2. View Task")
    print("3. Delete Task")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter new task: ")
        tasks.append(task)    # Add task to list
        print("Task added successfully!")

    elif choice == "2":
        show_tasks()    # Display all tasks

    elif choice == "3":
        show_tasks()

        if tasks:
            try:
                num = int(input("Enter task number to delete: "))

                if 1 <= num <= len(tasks):
                    delete = tasks.pop(num - 1)      # Remove task
                    print("Deleted:", delete)
                else:
                    print("Invalid task number.")

            except ValueError:
                print("Please enter a valid number.")

    elif choice == "4":
        print("Thank you for using To-Do List!")
        break

    else:
        print("Invalid choice. Try again.")    

       # Important:
# append() = Adds a new task
# enumerate() = Displays tasks with numbers
# pop() = Deletes a task
# len() = Counts total tasks
# try-except = Handles invalid input
# break = Exits the loop     
            