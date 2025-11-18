import tkinter as tk
from tkinter import messagebox, ttk
from datetime import datetime


class Event:
    def __init__(self, title, date, time, description, priority):
        self.title = title
        self.date = date
        self.time = time
        self.description = description
        self.priority = priority

    def get_details(self):
        return f"{self.date} {self.time} | {self.title} [{self.priority}]"


class CalendarLogic:
    def __init__(self):
        self.events_list = []

    def add_event(self, event):
        self.events_list.append(event)
        self.events_list.sort(key=lambda x: (x.date, x.time))

    def remove_event(self, index):
        if 0 <= index < len(self.events_list):
            del self.events_list[index]

    def get_all_events(self):
        return self.events_list

class TimeWiseApp:
    def __init__(self, root):
        self.logic = CalendarLogic()
        self.root = root
        self.root.title("TimeWise Calendar")
        self.root.geometry("600x450")

        self.setup_ui()

    def setup_ui(self):
        input_frame = tk.LabelFrame(self.root, text="Нова подія")
        input_frame.pack(fill="x", padx=10, pady=5)

        tk.Label(input_frame, text="Назва:").grid(row=0, column=0, padx=5, pady=5)
        self.entry_title = tk.Entry(input_frame)
        self.entry_title.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(input_frame, text="Дата (YYYY-MM-DD):").grid(row=0, column=2, padx=5, pady=5)
        self.entry_date = tk.Entry(input_frame)
        self.entry_date.grid(row=0, column=3, padx=5, pady=5)
        self.entry_date.insert(0, datetime.now().strftime("%Y-%m-%d"))

        tk.Label(input_frame, text="Час (HH:MM):").grid(row=1, column=0, padx=5, pady=5)
        self.entry_time = tk.Entry(input_frame)
        self.entry_time.grid(row=1, column=1, padx=5, pady=5)
        self.entry_time.insert(0, "12:00")

        tk.Label(input_frame, text="Пріоритет:").grid(row=1, column=2, padx=5, pady=5)
        self.combo_priority = ttk.Combobox(input_frame, values=["Високий", "Середній", "Низький"])
        self.combo_priority.current(1)
        self.combo_priority.grid(row=1, column=3, padx=5, pady=5)

        btn_add = tk.Button(input_frame, text="Додати подію", command=self.add_event_handler, bg="#4CAF50", fg="white")
        btn_add.grid(row=2, column=0, columnspan=4, sticky="we", padx=5, pady=5)

        list_frame = tk.LabelFrame(self.root, text="Ваш розклад")
        list_frame.pack(fill="both", expand=True, padx=10, pady=5)

        self.events_listbox = tk.Listbox(list_frame)
        self.events_listbox.pack(side="left", fill="both", expand=True, padx=5, pady=5)
        
        scrollbar = tk.Scrollbar(list_frame, orient="vertical", command=self.events_listbox.yview)
        scrollbar.pack(side="right", fill="y")
        self.events_listbox.config(yscrollcommand=scrollbar.set)

        btn_del = tk.Button(self.root, text="Видалити обрану подію", command=self.delete_event_handler, bg="#f44336", fg="white")
        btn_del.pack(fill="x", padx=10, pady=5)

    def add_event_handler(self):
        title = self.entry_title.get()
        date = self.entry_date.get()
        time = self.entry_time.get()
        priority = self.combo_priority.get()
        
        if not title or not date:
            messagebox.showwarning("Помилка", "Будь ласка, заповніть назву та дату!")
            return

        new_event = Event(title, date, time, "", priority)
        
        self.logic.add_event(new_event)
        
        self.refresh_list()
        self.clear_inputs()

    def delete_event_handler(self):
        selection = self.events_listbox.curselection()
        if not selection:
            messagebox.showinfo("Інфо", "Оберіть подію для видалення")
            return
            
        index = selection[0]
        self.logic.remove_event(index)
        self.refresh_list()

    def refresh_list(self):
        self.events_listbox.delete(0, tk.END)
        for event in self.logic.get_all_events():
            self.events_listbox.insert(tk.END, event.get_details())

    def clear_inputs(self):
        self.entry_title.delete(0, tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = TimeWiseApp(root)
    root.mainloop()
