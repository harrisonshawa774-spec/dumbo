import json
import os
import tkinter as tk
from tkinter import messagebox

FILE = "student.json"

DEFAULT = {
    'harrison': 'soya chunks and thobwa',
    'kennedy': 'kondolo and zigolo',
    'abigail': 'anything',
    'faith': 'food for pononos',
}


def load_data():
    """Load saved data if it exists, otherwise start with the defaults."""
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return dict(DEFAULT)


def save_data():
    with open(FILE, "w") as f:
        json.dump(student, f)


student = load_data()


def refresh_list():
    listbox.delete(0, tk.END)
    for name, pref in student.items():
        listbox.insert(tk.END, f"{name}: {pref}")


def add_person():
    name = name_entry.get().strip().lower()
    pref = pref_entry.get().strip()
    if not name or not pref:
        messagebox.showwarning("Missing info", "Enter both a name and a food preference.")
        return
    student[name] = pref
    save_data()
    refresh_list()
    name_entry.delete(0, tk.END)
    pref_entry.delete(0, tk.END)
    status.set(f"Saved {name}.")


def find_person():
    name = name_entry.get().strip().lower()
    if not name:
        messagebox.showwarning("Missing name", "Enter a name to look up.")
        return
    if name in student:
        status.set(f"{name} likes eating {student[name]}")
    else:
        status.set("Name not found")


def remove_person():
    name = name_entry.get().strip().lower()
    # Allow removing by selecting a row in the list too
    if not name and listbox.curselection():
        name = listbox.get(listbox.curselection()[0]).split(":")[0]
    if name in student:
        if messagebox.askyesno("Remove", f"Remove {name} and their preference?"):
            del student[name]
            save_data()
            refresh_list()
            name_entry.delete(0, tk.END)
            status.set(f"Removed {name}.")
    else:
        status.set("Name not found")


root = tk.Tk()
root.title("Food Preferences")
root.geometry("420x440")
root.resizable(False, False)

tk.Label(root, text="Food Preferences", font=("Arial", 16, "bold")).pack(pady=8)

listbox = tk.Listbox(root, width=50, height=10)
listbox.pack(padx=12)

form = tk.Frame(root)
form.pack(pady=10)
tk.Label(form, text="Name").grid(row=0, column=0, sticky="e", padx=4, pady=3)
name_entry = tk.Entry(form, width=30)
name_entry.grid(row=0, column=1)
tk.Label(form, text="Food preference").grid(row=1, column=0, sticky="e", padx=4, pady=3)
pref_entry = tk.Entry(form, width=30)
pref_entry.grid(row=1, column=1)

buttons = tk.Frame(root)
buttons.pack()
tk.Button(buttons, text="Add / Update", width=12, command=add_person).grid(row=0, column=0, padx=4, pady=4)
tk.Button(buttons, text="Find", width=12, command=find_person).grid(row=0, column=1, padx=4, pady=4)
tk.Button(buttons, text="Remove", width=12, command=remove_person).grid(row=0, column=2, padx=4, pady=4)

status = tk.StringVar(value="Ready.")
tk.Label(root, textvariable=status, wraplength=380, fg="#333").pack(pady=10)

refresh_list()
root.mainloop()