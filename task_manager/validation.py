import re
from datetime import datetime

def validate_task_title(title):
    if len(title.strip()) < 1:
        raise ValueError("Title cannot be empty!")

    if not re.match(r'^[A-Za-z0-9 ]+$', title):
        raise ValueError("Title can only contain letters and spaces")
    
def validate_task_description(description):
    if len(description.strip()) < 1:
        raise ValueError("Description cannot be empty!")   
    if not re.match(r'^[A-Za-z0-9 ,.!?-]+$', description): 
        raise ValueError("Description can only contain letters and spaces")
    
def validate_due_date(due_date):
    if len(due_date.strip()) < 1:
        raise ValueError("Due date cannot be empty!")
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Invalid date format. Please use DD-MM-YYYY")

