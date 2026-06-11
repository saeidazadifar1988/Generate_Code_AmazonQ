"""
CLI-based Task Tracker.

Allows users to add, list, and remove tasks interactively via the terminal.
Tasks are sorted by priority (1 = highest, 5 = lowest) in descending order.
"""


class Task:
    """Represents a single task with a name and a priority level."""

    def __init__(self, name, priority):
        """
        Args:
            name (str): The task description.
            priority (int or str): Priority level between 1 and 5.
        """
        self.name = name
        self.priority = int(priority)

    def __str__(self):
        return f"[Priority {self.priority}] {self.name}"


class TaskManager:
    """Manages an in-memory list of Task objects."""

    def __init__(self):
        """Initialize with an empty task list."""
        self.tasks = []

    def add_task(self, name, priority):
        """
        Create a new Task and insert it into the sorted task list.

        Args:
            name (str): The task description.
            priority (int or str): Priority level between 1 and 5.
        """
        task = Task(name, priority)
        self.tasks.append(task)
        self.tasks.sort(key=lambda x: x.priority, reverse=True)

    def list_tasks(self):
        """Print all tasks to stdout, or a message if the list is empty."""
        if not self.tasks:
            print("No tasks found.")
        for i, task in enumerate(self.tasks):
            print(f"{i + 1}. {task}")

    def remove_task(self, index):
        """
        Remove a task by its zero-based index.

        Args:
            index (int): Zero-based index of the task to remove.

        Raises:
            IndexError: If the index is out of range.
        """
        self.tasks.pop(index)


def print_menu():
    """Print the main menu options to stdout."""
    print("\nTask Tracker")
    print("1. Add task")
    print("2. List tasks")
    print("3. Remove task")
    print("4. Exit")


def main():
    """Run the interactive CLI task tracker loop."""
    manager = TaskManager()
    while True:
        print_menu()
        choice = input("Choose an option: ")

        if choice == "1":
            name = input("Enter task name: ")
            priority = input("Enter priority (1-5): ")
            try:
                manager.add_task(name, priority)
                print("Task added.")
            except ValueError:
                print("Invalid priority. Please enter an integer.")

        elif choice == "2":
            manager.list_tasks()

        elif choice == "3":
            manager.list_tasks()
            try:
                index = int(input("Enter task number to remove: "))
                manager.remove_task(index)
            except ValueError:
                print("Invalid input. Please enter a number.")
            print("Task removed.")

        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
