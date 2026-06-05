from models.user import User
from models.project import Project
from models.task import Task
from utils.storage import load_data, save_data
from colorama import Fore, Style


def display_menu():
    print("\n=== Project Management CLI ===")
    print("1. Create User")
    print("2. Create Project")
    print("3. Create Task")
    print("4. View Data")
    print("5. Save Data")
    print("6. Exit")


def find_by_id(items, item_id):
    for item in items:
        if item["id"] == item_id:
            return item
    return None


def view_data(data):
    print("\n--- Users ---")
    for user in data["users"]:
        print(user)

    print("\n--- Projects ---")
    for project in data["projects"]:
        print(project)

    print("\n--- Tasks ---")
    for task in data["tasks"]:
        print(task)


def main():
    data = load_data()

    while True:
        display_menu()
        choice = input("Choose an option: ")

        if choice == "1":
            name = input("Enter name: ")
            email = input("Enter email: ")

            user = User(name, email)
            data["users"].append(user.to_dict())

            print(Fore.GREEN + "User created successfully!" + Style.RESET_ALL)

        elif choice == "2":
            name = input("Enter project name: ")
            user_id = int(input("Enter user ID: "))
            due_date = input("Enter due date: ")

            user = find_by_id(data["users"], user_id)

            if user is None:
                print("User not found. Please create the user first.")
            else:
                project = Project(name, user_id, due_date)
                project_dict = project.to_dict()

                data["projects"].append(project_dict)
                user["project_ids"].append(project_dict["id"])

                print(Fore.GREEN + "Project created successfully!" + Style.RESET_ALL)

        elif choice == "3":
            title = input("Enter task title: ")
            project_id = int(input("Enter project ID: "))

            project = find_by_id(data["projects"], project_id)

            if project is None:
                print("Project not found. Please create the project first.")
            else:
                task = Task(title, project_id)
                task_dict = task.to_dict()

                data["tasks"].append(task_dict)
                project["task_ids"].append(task_dict["id"])

                print(Fore.GREEN + "Task created successfully!" + Style.RESET_ALL)

        elif choice == "4":
            view_data(data)

        elif choice == "5":
            save_data(data)
            print(Fore.GREEN + "Data saved successfully!" + Style.RESET_ALL)

        elif choice == "6":
            save_data(data)
            print("Data saved. Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()