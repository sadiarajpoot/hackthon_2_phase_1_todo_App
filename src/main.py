"""
Main Entry Point for Todo Application
"""
from todo_app.cli.menu import TodoMenu


def main():
    """Main function to run the todo application."""
    app = TodoMenu()
    app.run()


if __name__ == "__main__":
    main()