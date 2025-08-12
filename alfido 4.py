import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox
import json
import os

# Theme setup
ctk.set_appearance_mode("dark") 
ctk.set_default_color_theme("blue")  

FILE_NAME = "tasks.json"

# Load tasks from file
def load_tasks():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except json.JSONDecodeError:
            return []
    return []

# Save tasks to file
def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)

class ToDoApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("📝 Stylish To-Do List")
        self.geometry("450x500")
        self.resizable(False, False)

        self.tasks = load_tasks()

        # Entry for new task
        self.entry = ctk.CTkEntry(self, placeholder_text="Enter your task", font=ctk.CTkFont(size=14))
        self.entry.pack(pady=15, padx=20, fill="x")

        # Buttons
        self.button_frame = ctk.CTkFrame(self)
        self.button_frame.pack(pady=10)

        self.add_button = ctk.CTkButton(self.button_frame, text="➕ Add Task", command=self.add_task, corner_radius=8)
        self.add_button.pack(side="left", padx=10)

        self.remove_button = ctk.CTkButton(self.button_frame, text="❌ Remove Selected", command=self.remove_task, corner_radius=8, fg_color="#d65f5f")
        self.remove_button.pack(side="left", padx=10)

        # Listbox area
        self.list_frame = ctk.CTkFrame(self)
        self.list_frame.pack(pady=10, padx=20, fill="both", expand=True)

        self.scrollbar = tk.Scrollbar(self.list_frame)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.listbox = tk.Listbox(
            self.list_frame,
            font=("Segoe UI", 13),
            bg="#2b2b2b",
            fg="white",
            selectbackground="#1f6aa5",
            activestyle="none",
            yscrollcommand=self.scrollbar.set
        )
        self.listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.scrollbar.config(command=self.listbox.yview)

        self.refresh_listbox()

    def refresh_listbox(self):
        self.listbox.delete(0, tk.END)
        for task in self.tasks:
            self.listbox.insert(tk.END, task)

    def add_task(self):
        task = self.entry.get().strip()
        if not task:
            messagebox.showwarning("Warning", "Task cannot be empty.")
            return
        self.tasks.append(task)
        save_tasks(self.tasks)
        self.entry.delete(0, tk.END)
        self.refresh_listbox()

    def remove_task(self):
        selected = self.listbox.curselection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a task to remove.")
            return
        index = selected[0]
        task = self.tasks.pop(index)
        save_tasks(self.tasks)
        self.refresh_listbox()
        messagebox.showinfo("Removed", f"Removed task: {task}")

# Run the application
if __name__ == "__main__":
    app = ToDoApp()
    app.mainloop()
