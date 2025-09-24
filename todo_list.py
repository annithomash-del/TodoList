import tkinter as tk
from tkinter import messagebox, ttk
from datetime import datetime
import threading
import time
import pyttsx3  # Text-to-speech library
import random  # For motivational quotes

class ToDoListApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Mi Agenda")
        self.root.geometry("600x600")
        self.tasks = []

        # Initialize text-to-speech engine
        self.speech_engine = pyttsx3.init()
        self.speech_engine.setProperty("rate", 150)  # Set speech rate
        
        # Motivational Quotes
        self.motivational_quotes = [
            "Great job! Keep pushing forward! 🚀",
            "Every small step counts. You’re doing amazing! 🌟",
            "Success is built on small daily achievements! 🎯",
            "Well done! One more step closer to your dreams! 💪",
            "You did it! Keep the momentum going! 🎊",
        ]
        
        # Set the background color
        self.root.configure(bg="#C5BCD5")  

        # Title Label
        tk.Label(root, text="To-Do List", font=("Arial", 16, "bold"),bg="#C5BCD5", fg="#5C4033").pack(pady=10)

        # Filter Section
        filter_frame = tk.Frame(root, bg="#C5BCD5")
        filter_frame.pack(pady=10)

        tk.Label(filter_frame, text="Filter by Priority:",bg="#C5BCD5", fg="#5C4033").pack(side=tk.LEFT, padx=5)
        self.priority_filter = ttk.Combobox(
            filter_frame, values=["All", "Low", "Medium", "High"], state="readonly"
        )
        self.priority_filter.current(0)
        self.priority_filter.pack(side=tk.LEFT, padx=5)

        tk.Label(filter_frame, text="Filter by Status:",bg="#C5BCD5", fg="#5C4033").pack(side=tk.LEFT, padx=5)
        self.status_filter = ttk.Combobox(
            filter_frame, values=["All", "Pending", "Done"], state="readonly"
        )
        self.status_filter.current(0)
        self.status_filter.pack(side=tk.LEFT, padx=5)

        tk.Button(filter_frame, text="Apply Filters", command=self.apply_filters, bg="#C2B280", fg="white").pack(side=tk.LEFT, padx=10)

        # Task Entry Section
        entry_frame = tk.Frame(root,bg="#C5BCD5")
        entry_frame.pack(pady=10)

        tk.Label(entry_frame, text="Task Name:",bg="#C5BCD5", fg="#5C4033").grid(row=0, column=0, padx=5, pady=5)
        self.task_name_entry = tk.Entry(entry_frame, width=30)
        self.task_name_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(entry_frame, text="Date (DD-MM-YYYY)",bg="#C5BCD5", fg="#5C4033").grid(row=1, column=0, padx=5, pady=5)
        self.task_date_entry = tk.Entry(entry_frame, width=30)
        self.task_date_entry.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(entry_frame, text="Time (HH:MM AM/PM):",bg="#C5BCD5", fg="#5C4033").grid(row=2, column=0, padx=5, pady=5)
        self.task_time_entry = tk.Entry(entry_frame, width=30)
        self.task_time_entry.grid(row=2, column=1, padx=5, pady=5)

        tk.Label(entry_frame, text="Priority:",bg="#C5BCD5", fg="#5C4033").grid(row=3, column=0, padx=5, pady=5)
        self.priority_combobox = ttk.Combobox(
            entry_frame, values=["Low", "Medium", "High"], state="readonly"
        )
        self.priority_combobox.current(0)
        self.priority_combobox.grid(row=3, column=1, padx=5, pady=5)

        tk.Button(entry_frame, text="Add Task", command=self.add_task, bg="#C2B280", fg="white").grid(row=4, columnspan=2, pady=10)

        # Task List
        self.task_listbox = tk.Listbox(root, font=("Arial", 12), width=50, height=15,bg="#FAF0E6", fg="#5C4033")
        self.task_listbox.pack(pady=10)

        # Buttons
        button_frame = tk.Frame(root,bg="#C5BCD5")
        button_frame.pack(pady=10)

        tk.Button(button_frame, text="Mark as Done", command=self.mark_done, bg="#C2B280", fg="white").pack(side=tk.LEFT, padx=10)
        tk.Button(button_frame, text="Delete Task", command=self.delete_task, bg="#C2B280", fg="white").pack(side=tk.LEFT, padx=10)

        # Start Alarm Checker Thread
        threading.Thread(target=self.check_alarms, daemon=True).start()

    def add_task(self): 
        name = self.task_name_entry.get().strip()
        date = self.task_date_entry.get().strip()
        time_ = self.task_time_entry.get().strip()
        priority = self.priority_combobox.get()

        if not name or not date or not time_:
            messagebox.showerror("Error", "All fields must be filled!")
            return

        try:
            alarm_time = datetime.strptime(f"{date} {time_}", "%d-%m-%Y %I:%M %p")
        except ValueError:
            messagebox.showerror("Error", "Invalid date or time format!")
            return

        self.tasks.append({
            "name": name,
            "datetime": alarm_time,
            "priority": priority,
            "status": "Pending",
        })
        self.refresh_task_list()
        
        # Clear fields after adding task
        self.task_name_entry.delete(0, tk.END)
        self.task_date_entry.delete(0, tk.END)
        self.task_time_entry.delete(0, tk.END)
        self.priority_combobox.current(0)  # Reset priority to "Low"

    def mark_done(self):
        selected_index = self.task_listbox.curselection()
        if not selected_index:
            messagebox.showerror("Error"," please select a task to mark as done.")
            return
        index=selected_index[0]
        self.tasks[index]["status"] = "Done"
        quote = random.choice(self.motivational_quotes)
        messagebox.showinfo("Task Completed", f"👏 {self.tasks[index]['name']} is done!\n\n{quote}")
        self.refresh_task_list()

    def refresh_task_list(self):
        self.task_listbox.delete(0,tk.END)
        for task in self.tasks:
             status_icon = "👏" if task["status"] == "Done" else "(Pending)"
             formatted_time = task["datetime"].strftime("%d-%m-%Y %I:%M %p")
             self.task_listbox.insert(tk.END, f"{task['name']} - {task['priority']} - {formatted_time} {status_icon}")

            
    def delete_task(self):
        selected_index = self.task_listbox.curselection()
        if not selected_index:
            messagebox.showerror("Error", "Please select a task to delete.")
            return
        index = selected_index[0]
        del self.tasks[index]
        self.refresh_task_list()
        

 
    def apply_filters(self):
        priority_filter = self.priority_filter.get()
        status_filter = self.status_filter.get()

        self.task_listbox.delete(0, tk.END)
        for task in self.tasks:
            if (
                (priority_filter == "All" or task["priority"] == priority_filter)
                and (status_filter == "All" or task["status"] == status_filter)
            ):
                status = "(Done)" if task["status"] == "Done" else "(Pending)"
                self.task_listbox.insert(
                    tk.END, f"{task['name']} - {task['priority']} - {task['datetime']} {status}"
                )

    def speak(self, text):
        """Speaks the given text using the text-to-speech engine."""
        def _speak():
            self.speech_engine.say(text)
            self.speech_engine.runAndWait()
        threading.Thread(target=_speak, daemon=True).start()

    def check_alarms(self):
        while True:
            now = datetime.now()
            for task in self.tasks:
                if task["status"] == "Pending" and now >= task["datetime"]:
                    #task["status"] = "Done"  # Mark as done before alarm
                    self.root.after(
                        0, lambda task=task: self.trigger_alarm(task)
                    )
                    time.sleep(60)
                   
    def trigger_alarm(self, task):
        threading.Thread(target=self.speak, args=(f"Time for task: {task['name']}",),daemon=True).start()
        messagebox.showinfo("Alarm", f"Time for task: {task['name']}")
        self.refresh_task_list()


if __name__ == "__main__":
    root = tk.Tk()
    app = ToDoListApp(root)
    root.mainloop()
