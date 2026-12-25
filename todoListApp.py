"""
Build a simple to-do list app
Write a small program that helps a person manage a list of tasks. It should store the tasks in a list, use functions to organize the code, and put the logic in a class. Start simple. You can add more later.
Plan it. Before you code, list the actions your program needs. For example: add a task, mark a task as complete, and show all tasks.
Write helper functions. Store the tasks in a list, and write one short function for each action. Think about what each function takes in, and what it returns or changes. Test each function by itself before you combine them.
Turn it into a class. Make a class, for example TodoList. Add a constructor (__init__), turn your functions into methods, then create an object and use it.
Extra (optional). Add a menu loop that lets the user choose an action, a way to remove tasks, a “clear completed” action, or a check that handles a task number that does not exist.
You are done when one TodoList object can add tasks, mark them complete, and show them.
"""

class TodoList:
    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        self.tasks.append({"task": task, "completed": False})

    def mark_complete(self, task_number):
        if 0 <= task_number < len(self.tasks):
            self.tasks[task_number]["completed"] = True
        else:
            print("Task number does not exist.")

    def show_tasks(self):
        for i, task in enumerate(self.tasks):
            status = "✓" if task["completed"] else " "
            task_display = ''.join(c + '\u0336' for c in task["task"]) if task["completed"] else task["task"]
            print(f"{i + 1}. [{status}] {task_display}")

aiStudentPractice_tasks = TodoList()
aiStudentPractice_tasks.add_task("Study for Python Foundations")
aiStudentPractice_tasks.add_task("Study for Coding and Prompt Writing")
aiStudentPractice_tasks.add_task("Take the exams")
aiStudentPractice_tasks.add_task("Celebrate")
aiStudentPractice_tasks.mark_complete(0)
aiStudentPractice_tasks.show_tasks()