tasks = []

def show_tasks():
    if not tasks:
        print("No tasks yet.")
    else:
        for i, t in enumerate(tasks, 1):
            status = "✓" if t[1] else "✗"
            print(f"{i}. {t[0]} [{status}]")

def add_task():
    task = input("Enter task: ").strip()
    if task:
        tasks.append([task, False])
        print("Task added.")

def mark_done():
    show_tasks()
    try:
        idx = int(input("Task number to mark done: "))
        if 1 <= idx <= len(tasks):
            tasks[idx-1][1] = True
            print("Task updated.")
    except:
        print("Invalid choice.")

def remove_task():
    show_tasks()
    try:
        idx = int(input("Task number to remove: "))
        if 1 <= idx <= len(tasks):
            tasks.pop(idx-1)
            print("Task removed.")
    except:
        print("Invalid choice.")

def menu():
    while True:
        print("\n1. View tasks\n2. Add task\n3. Mark task as done\n4. Remove task\n5. Exit")
        choice = input("Choose: ")
        if choice == '1':
            show_tasks()
        elif choice == '2':
            add_task()
        elif choice == '3':
            mark_done()
        elif choice == '4':
            remove_task()
        elif choice == '5':
            break
        else:
            print("Invalid choice.")

menu()
