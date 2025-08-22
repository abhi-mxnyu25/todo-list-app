import os
import tkinter as tk
from tkinter import messagebox
from dotenv import load_dotenv
from google import genai

class TodoGUI:
    def __init__(self):
        load_dotenv()  # load API key from .env
        api_key = os.getenv("GEMINI_API_KEY")
        self.client = genai.Client(api_key=api_key) if api_key else None

        self.root = tk.Tk()
        self.root.title("To-Do List App")
        self.tasks = []  # store (description, done_bool) tuples
        self.create_widgets()

    def create_widgets(self):
        self.task_entry = tk.Entry(self.root, width=50)
        self.task_entry.pack(pady=10)

        self.add_button = tk.Button(self.root, text="Add Task", command=self.add_task)
        self.add_button.pack(pady=5)

        self.mark_button = tk.Button(self.root, text="Mark Task Done", command=self.mark_done_task)
        self.mark_button.pack(pady=5)

        self.suggest_button = tk.Button(self.root, text="AI Suggestions", command=self.ai_suggestions)
        self.suggest_button.pack(pady=5)

        self.task_listbox = tk.Listbox(self.root, width=60, height=15)
        self.task_listbox.pack(pady=10)

        self.delete_button = tk.Button(self.root, text="Delete Task", command=self.delete_task)
        self.delete_button.pack(pady=5)

    def add_task(self):
        desc = self.task_entry.get().strip()
        if not desc:
            messagebox.showwarning("Warning", "Please enter a task!")
            return
        # add as (description, False)
        self.tasks.append((desc, False))
        self.task_listbox.insert(tk.END, desc)
        self.task_entry.delete(0, tk.END)

    def mark_done_task(self):
        sel = self.task_listbox.curselection()
        if not sel:
            messagebox.showwarning("Warning", "Select a task to mark done!")
            return
        idx = sel[0]
        desc, done = self.tasks[idx]
        if done:
            messagebox.showinfo("Info", "Task already marked done.")
            return
        # update internal list
        self.tasks[idx] = (desc, True)
        # update listbox display with ✓ prefix
        self.task_listbox.delete(idx)
        self.task_listbox.insert(idx, f"✓ {desc}")

    def delete_task(self):
        sel = self.task_listbox.curselection()
        if not sel:
            messagebox.showwarning("Warning", "Please select a task to delete!")
            return
        idx = sel[0]
        self.task_listbox.delete(idx)
        self.tasks.pop(idx)

    def ai_suggestions(self):
        if not self.client:
            messagebox.showwarning("Warning", "No API key found. Set up .env first.")
            return
        context = self.task_entry.get().strip()
        if not context:
            messagebox.showwarning("Warning", "Enter a prompt for suggestions!")
            return
        try:
            resp = self.client.models.generate_content(
                model="gemini-2.5-flash",
                contents=f"Suggest 3 actionable tasks for: {context}"
            )
            suggestions = resp.text.strip().split("\n")
            for suggestion in suggestions:
                sug = suggestion.strip().lstrip("0123456789. ")
                if sug:
                    self.tasks.append((sug, False))
                    self.task_listbox.insert(tk.END, sug)
        except Exception as e:
            messagebox.showerror("Error", f"AI error: {e}")

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    TodoGUI().run()
