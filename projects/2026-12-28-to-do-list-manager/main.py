import sys

def main():
    tasks = []
    print("Simple To-Do List (Type 'quit' to exit)")
    
    while True:
        task = input("\nEnter a task: ")
        if task.lower() == 'quit':
            break
        tasks.append(task)
        print("Current List:")
        for i, item in enumerate(tasks, 1):
            print(f"{i}. {item}")

if __name__ == "__main__":
    main()
