from models.user import User
from models.project import Project
from models.task import Task
from utils.storage import load_data, save_data


def display_menu():
    print("\n=== Project Management CLI ===")
    print("1. Create User")
    print("2. Create Project")
    print("3. Create Task")
    print("4. View Data")
    print("5. Save Data")
    print("6. Exit")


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

            print("User created successfully!")

        elif choice == "2":
            name = input("Enter project name: ")
            user_id = int(input("Enter user ID: "))
            due_date = input("Enter due date: ")

            project = Project(name, user_id, due_date)
            data["projects"].append(project.to_dict())

            print("Project created successfully!")

        elif choice == "3":
            title = input("Enter task title: ")
            project_id = int(input("Enter project ID: "))

            task = Task(title, project_id)
            data["tasks"].append(task.to_dict())

            print("Task created successfully!")

        elif choice == "4":
            print(data)

        elif choice == "5":
            save_data(data)
            print("Data saved successfully!")

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()