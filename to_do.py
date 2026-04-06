# Load existing items
# 1. create a new item
# 2. list items
# 3. mark item as complete
# 4. save items

import json

file_name = "todo_list.json"

def load_tasks():
    try:
        with open(file_name, 'r') as file:
            return json.load(file)
    except:
        return {"tasks": []}
def save_tasks(tasks):
    try:
        with open(file_name, 'w') as file:
            json.dump(tasks,file)
    except:
        print("Failed to save")

def view_tasks():
    pass
def create_task(tasks):
    description = input("Enter the task description: ").strip()
    if description:
        tasks["tasks"].append({"description":description,"complete":False})
        save_tasks(tasks)
        print("Task added")
    else:
        print("Description can not be empty.")
def mark_task_complete():
    pass
def main():
    tasks = load_tasks()

    while True:
        print("\n To-do list manager")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Complete Task")
        print("4. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == '1':
            view_tasks()
        elif choice == '2':
            create_task()
        elif choice == '3':
            mark_task_complete()
        elif choice == '4':
            print('Goodbye!👋😄')
            break
        else:
            print("Invalid choice! Please try again!")
main()
