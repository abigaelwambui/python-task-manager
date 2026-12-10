import re
from datetime import datetime

def validate_task_title(title):
    if not title.strip():
        raise ValueError("Title cannot be empty!")
    if not re.match(r'^[A-Za-z ]+$', title):
        raise ValueError("Title can only contain letters and spaces")
    
def validate_task_description(description):
    if not description.strip():
        raise ValueError("Description cannot be empty!")   
    if not re.match(r'^[A-Za-z0-9 ,.!?-]+$', description): 
        raise ValueError("Description can only contain letters and spaces")
    
def validate_due_date(due_date):
    if not due_date.strip():
        raise ValueError("Due date cannot be empty!")
    try:
        datetime.strptime(due_date, "%d-%m-%Y")
    except ValueError:
        raise ValueError("Invalid date format. Please use DD-MM-YYYY")

