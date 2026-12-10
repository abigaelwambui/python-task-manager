# Import functions from task_manager.task_utils package
from task_manager import task_utils


# Define the main function
def main():
    while True:
        print("Task Management System")
        print("1. Add Task")
        print("2. Mark Task as Complete")
        print("3. View Pending Tasks")
        print("4. View Progress")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ")

        try:   
            if choice == "1":
                title = input("Please the title of the task: ")
                task_utils.validation.validate_task_title(title)

                description = input("Please enter the task description: ")
                task_utils.validation.validate_task_description(description)

                due_date = input("Please enter the due date (DD-MM-YYYY): ")
                task_utils.validation.validate_due_date(due_date)

                task_utils.add_task(title, description, due_date)

            elif choice == "2":
                # title = input("Please the title of the task: ")
                index = int(input("Enter the task number: ")) - 1


                task_utils.mark_task_as_complete(index)

            elif choice == "3":
                task_utils.view_pending_tasks()

            elif choice == "4":
                print(task_utils.calculate_progress(task_utils.tasks))

            elif choice == "5":
                print("Exiting the program...")
                break
            else:
                print("Invalid choice. Please try again.")

        except ValueError as e:
            print(f"Error: {e}")
        
if __name__ == "__main__":
    main()
