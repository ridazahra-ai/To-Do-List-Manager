from todo import Todo
from task import Task
from storage import Storage

def main():

    todo = Todo()
    storage = Storage()

    todo.tasks = storage.load_tasks()

    while True:

        print("\n==== To-Do List Manager ====")
        print("\n1. Add Task")
        print("2. View Tasks")
        print("3. Search Task")
        print("4. Update Task")
        print("5. Complete Task")
        print("6. Delete Task")
        print("7. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            title = input("Enter Title: ")
            description = input("Enter Description: ")
            priority = input("Enter Priority Level: ")

            task = Task(
                title,
                description,
                priority
            )

            if todo.add_task(task):
                storage.save_tasks(todo.tasks)
                print("\nTask added successfully.")

            else:
                print("\nTask already exists.")

        elif choice == "2":

            tasks = todo.display_tasks()

            if not tasks:
                print("\nNo task found.")
            else:
                for task in tasks:
                    print("-" * 40)
                    print(task)
        
        elif choice == "3":

            title = input("\nEnter Title: ")
            task = todo.search_task(title)
            
            if task:
                print("-" * 40)
                print(task)
            else:
                print("\nNo task found.")

        elif choice == "4":

            title = input("\nEnter Title: ")
            new_title = input("Enter new title: ")
            new_description = input("Enter new description: ")
            new_priority = input("Enter new priority: ")

            if todo.update_task(
                title,
                new_title,
                new_description,
                new_priority
            ):
                storage.save_tasks(todo.tasks)
                print("\nTask updated successfully.")
            else:
                print("\nTask not found.")

        elif choice == "5":

            title = input("\nEnter Title: ")

            if todo.complete_task(title):
                storage.save_tasks(todo.tasks)
                print("\nTask Completed.")
            
            else:
                print("\nTask doesn't exist or already completed.")

        elif choice == "6":

            title = input("\nEnter Title: ")

            if todo.delete_task(title):
                storage.save_tasks(todo.tasks)
                print("\nTask deleted successfully.")
            
            else:
                print("\nTask doesn't exist or already deleted.")

        elif choice == "7":

            storage.save_tasks(todo.tasks)
            print("\nGoodBye...")
            break

        else:
            print("\nPlease enter valid choice: ")

main()
