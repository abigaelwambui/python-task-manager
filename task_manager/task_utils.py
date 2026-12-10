from datetime import datetime

# Import validation functions
from task_manager import validation

# Define tasks list
tasks = []

# Implement add_task function
def add_task(title, description, due_date):
    validation.validate_task_title(title)
    validation.validate_task_description(description)
    validation.validate_due_date(due_date)
    
    tasks.append({"title": title, "description": description, "due_date": due_date, "completed": False})
    print("Task added successfully!")

    
# Implement mark_task_as_complete function
def mark_task_as_complete(index, tasks=tasks):
    if 0 <= index < len(tasks):
        if tasks[index]["completed"]:
            print("Task already completed")
        else:
            tasks[index]["completed"] = True
            print("Task marked as complete!")
    else:
        print("Invalid task index")
    # found = False
    # for index, task in enumerate(tasks):
    #     if (task["title"].casefold() == title.casefold() or str(index + 1) == title.strip()):
    #         found = True

    #         if task["completed"]:
    #             print("Task already completed")
             
    #         else:
    #             task["completed"] = True
    #             print("Task marked as complete!")
              
    #         break
            
    # if not found:
    #     print(f"Task {title} is not in tasks list")


    
    
# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
    pending_tasks = 0
    for task in tasks:
        if not task["completed"]:
            print(task)
            pending_tasks += 1

    if pending_tasks == 0:
        print("There are no pending tasks.")


 

# Implement calculate_progress function
def calculate_progress(tasks=tasks):
    total = len(tasks)

    if total == 0:
        return 0.0

    completed = 0

    for task in tasks:
        if task["completed"]:
            completed += 1

    progress = (completed / total) * 100       
    return progress