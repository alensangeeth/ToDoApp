FILENAME = "tasks.txt"

def load_tasks(filename):
    try:
        with open(filename, "r") as file:
            return [line.strip() for line in file.readlines()]
    except FileNotFoundError:
        return []

def save_tasks(filename, tasks):
    with open(filename, "w") as file:
        for task in tasks:
            file.write(task + "\n")

def add_task(tasks, task):
    tasks.append(task)

def remove_task(tasks, index):
    if 0 <= index < len(tasks):
        tasks.pop(index)
        return True
    return False

def view_tasks(tasks):
    if not tasks:
        print("No tasks found.")
    else:
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")

def main():
    tasks = load_tasks(FILENAME)
    
    while True:
        print("\n___To-Do List___")
        print("1. View tasks")
        print("2. Add task")
        print("3. Remove task")
        print("4. Exit")
        
        choice = input("Enter your choice (1-4): ")
        
        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            task = input("Enter new task: ")
            add_task(tasks, task)
            save_tasks(FILENAME, tasks)
            print("Task added.")
        elif choice == "3":
            view_tasks(tasks)
            try:
                index = int(input("Enter task number to remove: ")) - 1
                if remove_task(tasks, index):
                    save_tasks(FILENAME, tasks)
                    print("Task removed.")
                else:
                    print("Invalid task number.")
            except ValueError:
                print("Please enter a valid number.")
        elif choice == "4":
            print("Exited...")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
