"""
Enhanced Menu Interface for Todo Application
"""
from todo_app.services.task_service import TaskService
from todo_app.storage.in_memory_storage import InMemoryStorage
import os


class TodoMenu:
    """
    Enhanced command-line interface for the todo application.
    Provides menu options for task operations with improved UI/UX.
    """
    def __init__(self):
        self.storage = InMemoryStorage()
        self.task_service = TaskService(self.storage)

    def clear_screen(self):
        """Clear the terminal screen."""
        os.system('cls' if os.name == 'nt' else 'clear')

    def print_header(self, title="TODO APPLICATION"):
        """Print a styled header."""
        print("\n" + "="*60)
        print(f"{title:^60}")
        print("="*60)

    def print_footer(self):
        """Print a styled footer."""
        print("="*60)

    def print_section_header(self, title):
        """Print a styled section header."""
        print(f"\n{'='*50}")
        print(f"  {title}")
        print(f"{'='*50}")

    def display_menu(self):
        """Display the main menu options with enhanced styling."""
        self.clear_screen()
        self.print_header()

        print(" > MAIN MENU")
        print(" " + "-"*58)
        print("  1. Add New Task")
        print("  2. View All Tasks")
        print("  3. Update Existing Task")
        print("  4. Delete Task")
        print("  5. Mark Task Complete/Incomplete")
        print("  6. Exit Application")
        print(" " + "-"*58)

        self.print_footer()

    def get_user_choice(self) -> str:
        """Get user's menu choice with enhanced prompt."""
        try:
            print("\n ? Please select an option 1-6: ", end=" ")
            choice = input().strip()
            return choice
        except (EOFError, KeyboardInterrupt):
            print("\n\n* Exiting application...")
            return "6"

    def add_task(self):
        """Add a new task via CLI with enhanced UI."""
        self.clear_screen()
        self.print_header("ADD NEW TASK")

        print("\n> Enter task details:")
        title = input("  Title: ").strip()

        if not title:
            print("\n* Error: Task title cannot be empty!")
            input("\nPress Enter to continue...")
            return

        description = input("  Description (optional): ").strip()
        if not description:
            description = None

        try:
            task = self.task_service.add_task(title, description)
            print(f"\n* Task added successfully!")
            print(f"   ID: {task.id}")
            print(f"   Title: {task.title}")
            if task.description:
                print(f"   Description: {task.description}")
        except ValueError as e:
            print(f"\n* Error: {e}")

        input("\nPress Enter to continue...")

    def view_tasks(self):
        """View all tasks via CLI with enhanced formatting."""
        self.clear_screen()
        self.print_header("VIEW ALL TASKS")

        tasks = self.task_service.get_all_tasks()

        if not tasks:
            print("\n> No tasks found.")
            print("   + Add some tasks to get started!")
        else:
            print(f"\n> Total Tasks: {len(tasks)}")
            print(" " + "-"*60)

            for i, task in enumerate(tasks, 1):
                status_icon = "X" if task.completed else "O"
                status_text = "COMPLETED" if task.completed else "PENDING"

                print(f"  {i}. [{status_icon}] ID: {task.id}")
                print(f"     {task.title}")
                print(f"     Status: {status_text}")

                if task.description:
                    print(f"     Description: {task.description}")

                print(f"     {'-'*40}")

    def update_task(self):
        """Update an existing task via CLI with enhanced UI."""
        self.clear_screen()
        self.print_header("UPDATE TASK")

        print("\n> Enter task ID to update:")
        try:
            task_id = int(input("  Task ID: ").strip())
        except ValueError:
            print("\n* Error: Invalid task ID. Please enter a number.")
            input("\nPress Enter to continue...")
            return

        # Check if task exists
        existing_task = self.task_service.get_task(task_id)
        if not existing_task:
            print(f"\n* Error: Task with ID {task_id} does not exist.")
            input("\nPress Enter to continue...")
            return

        print(f"\n> Current task details:")
        print(f"  ID: {existing_task.id}")
        print(f"  Title: {existing_task.title}")
        print(f"  Status: {'COMPLETED' if existing_task.completed else 'PENDING'}")
        if existing_task.description:
            print(f"  Description: {existing_task.description}")

        print(f"\n> Enter new details (press Enter to keep current):")
        new_title = input(f"  New Title (current: '{existing_task.title}'): ").strip()
        if not new_title or new_title == existing_task.title:
            new_title = None  # Keep existing title

        new_description = input(f"  New Description (current: '{existing_task.description or 'None'}'): ").strip()
        if new_description == str(existing_task.description) if existing_task.description else "" or (not new_description and existing_task.description is None):
            new_description = None  # Keep existing description

        try:
            updated_task = self.task_service.update_task(task_id, new_title, new_description)
            if updated_task:
                print(f"\n* Task {task_id} updated successfully!")
                print(f"   New Title: {updated_task.title}")
                if updated_task.description:
                    print(f"   New Description: {updated_task.description}")
            else:
                print(f"\n* Error: Failed to update task {task_id}")
        except ValueError as e:
            print(f"\n* Error: {e}")

        input("\nPress Enter to continue...")

    def delete_task(self):
        """Delete a task via CLI with enhanced UI."""
        self.clear_screen()
        self.print_header("DELETE TASK")

        print("\n> Enter task ID to delete:")
        try:
            task_id = int(input("  Task ID: ").strip())
        except ValueError:
            print("\n* Error: Invalid task ID. Please enter a number.")
            input("\nPress Enter to continue...")
            return

        # Confirm deletion
        existing_task = self.task_service.get_task(task_id)
        if not existing_task:
            print(f"\n* Error: Task with ID {task_id} does not exist.")
            input("\nPress Enter to continue...")
            return

        print(f"\n> Task to delete:")
        print(f"  ID: {existing_task.id}")
        print(f"  Title: {existing_task.title}")
        if existing_task.description:
            print(f"  Description: {existing_task.description}")

        print(f"\n? Are you sure you want to delete this task?")
        confirm = input("  Type 'yes' to confirm deletion: ").strip().lower()

        if confirm in ['yes', 'y']:
            if self.task_service.delete_task(task_id):
                print(f"\n* Task {task_id} deleted successfully!")
            else:
                print(f"\n* Error: Failed to delete task {task_id}")
        else:
            print(f"\n* Deletion cancelled.")

        input("\nPress Enter to continue...")

    def toggle_task_status(self):
        """Toggle task completion status via CLI with enhanced UI."""
        self.clear_screen()
        self.print_header("TOGGLE TASK STATUS")

        print("\n> Enter task ID to toggle completion status:")
        try:
            task_id = int(input("  Task ID: ").strip())
        except ValueError:
            print("\n* Error: Invalid task ID. Please enter a number.")
            input("\nPress Enter to continue...")
            return

        task = self.task_service.get_task(task_id)
        if not task:
            print(f"\n* Error: Task with ID {task_id} does not exist.")
            input("\nPress Enter to continue...")
            return

        status_text = "COMPLETED" if task.completed else "PENDING"
        new_status_text = "PENDING" if task.completed else "COMPLETED"
        status_icon = "X" if task.completed else "O"
        new_status_icon = "O" if task.completed else "X"

        print(f"\n> Task to update:")
        print(f"  ID: {task.id}")
        print(f"  Title: {task.title}")
        print(f"  Current Status: {status_text}")

        print(f"\n* Toggling status from [{status_icon}] {status_text} to [{new_status_icon}] {new_status_text}...")

        updated_task = self.task_service.toggle_task_status(task_id)
        if updated_task:
            final_status = "COMPLETED" if updated_task.completed else "PENDING"
            final_icon = "X" if updated_task.completed else "O"
            print(f"\n* Task {task_id} marked as {final_status}!")
            print(f"   [{final_icon}] {updated_task.title}")
        else:
            print(f"\n* Error: Failed to update task {task_id}")

        input("\nPress Enter to continue...")

    def run(self):
        """Run the main application loop with enhanced UI."""
        self.clear_screen()
        print("** Welcome to the Enhanced Todo Application! **")
        print("   Manage your tasks with style and ease.")

        while True:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == "1":
                self.add_task()
            elif choice == "2":
                self.view_tasks()
                input("\nPress Enter to continue...")
            elif choice == "3":
                self.update_task()
            elif choice == "4":
                self.delete_task()
            elif choice == "5":
                self.toggle_task_status()
            elif choice == "6":
                self.clear_screen()
                self.print_header("GOODBYE")
                print("\n** Thank you for using the Todo Application! **")
                print("   Have a great day!")
                self.print_footer()
                break
            else:
                print("\n*** Invalid choice. Please enter a number between 1 and 6. ***")
                input("\nPress Enter to continue...")