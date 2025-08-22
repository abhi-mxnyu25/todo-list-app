import os
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

class TodoApp:
    def __init__(self):
        self.tasks = []
        # Initialize Gemini API (optional)
        api_key = os.getenv('GEMINI_API_KEY')
        if api_key:
            self.client = genai.Client(api_key=api_key)
        else:
            self.client = None
    
    def display_menu(self):
        print("\n===== TO-DO LIST APP =====")
        print("1. Add Task")
        print("2. View Tasks") 
        print("3. Mark Task as Done")
        print("4. Delete Task")
        print("5. AI Task Suggestions (if API available)")
        print("6. Exit")
        print("=" * 25)
    
    def add_task(self):
        task = input("Enter task description: ").strip()
        if task:
            self.tasks.append({"description": task, "done": False})
            print(f"Task '{task}' added successfully!")
        else:
            print("Task cannot be empty!")
    
    def view_tasks(self):
        if not self.tasks:
            print("No tasks available!")
            return
        
        print("\n--- YOUR TASKS ---")
        for i, task in enumerate(self.tasks, 1):
            status = "✓" if task["done"] else "✗"
            print(f"{i}. [{status}] {task['description']}")
    
    def mark_done(self):
        self.view_tasks()
        if not self.tasks:
            return
            
        try:
            index = int(input("Enter task number to mark as done: ")) - 1
            if 0 <= index < len(self.tasks):
                self.tasks[index]["done"] = True
                print("Task marked as done!")
            else:
                print("Invalid task number!")
        except ValueError:
            print("Please enter a valid number!")
    
    def delete_task(self):
        self.view_tasks()
        if not self.tasks:
            return
            
        try:
            index = int(input("Enter task number to delete: ")) - 1
            if 0 <= index < len(self.tasks):
                deleted_task = self.tasks.pop(index)
                print(f"Task '{deleted_task['description']}' deleted!")
            else:
                print("Invalid task number!")
        except ValueError:
            print("Please enter a valid number!")
    
    def ai_suggestions(self):
        if not self.client:
            print("AI features not available. Please set up your Gemini API key.")
            return
        
        try:
            context = input("What kind of tasks do you need help with? ")
            response = self.client.models.generate_content(
                model="gemini-2.5-flash",
                contents=f"Suggest 3 specific, actionable tasks for someone who wants to {context}. Keep each suggestion brief and practical."
            )
            print("\n--- AI TASK SUGGESTIONS ---")
            print(response.text)
        except Exception as e:
            print(f"Error getting AI suggestions: {e}")
    
    def run(self):
        print("Welcome to your Personal To-Do List!")
        
        while True:
            self.display_menu()
            choice = input("Choose an option (1-6): ").strip()
            
            if choice == "1":
                self.add_task()
            elif choice == "2":
                self.view_tasks()
            elif choice == "3":
                self.mark_done()
            elif choice == "4":
                self.delete_task()
            elif choice == "5":
                self.ai_suggestions()
            elif choice == "6":
                print("Thank you for using To-Do List App!")
                break
            else:
                print("Invalid choice! Please try again.")

if __name__ == "__main__":
    app = TodoApp()
    app.run()
