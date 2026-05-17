import tkinter as tk
import random
import json
import os

# -----------------------------
# DATA
# -----------------------------
students = ["Maverick", "Lucas", "Swastik", "Jiayuan", "Venya", "Julian", "Danuta", "Lisa", "Junzhe", "Saatvik", "Nikol", "Emilia", "Pavan", "Yana", "Maks", "Abhaysurya", "Leonard","Marcin"]
file_name = "students.json"

# Load saved list
if os.path.exists(file_name):
    with open(file_name, "r") as f:
        available_students = json.load(f)
else:
    available_students = students.copy()

# -----------------------------
# FUNCTIONS
# -----------------------------
def save_data():
    with open(file_name, "w") as f:
        json.dump(available_students, f)

def pick_student():
    global available_students

    if len(available_students) == 0:
        available_students = students.copy()

    chosen = random.choice(available_students)
    available_students.remove(chosen)
    save_data()

    name_label.config(text=chosen)

# -----------------------------
# UI SETUP
# -----------------------------
root = tk.Tk()
root.title("Student Selector")
root.geometry("400x300")

title = tk.Label(root, text="Random Student Picker", font=("Arial", 16))
title.pack(pady=20)

name_label = tk.Label(root, text="Click the button", font=("Arial", 24))
name_label.pack(pady=30)

button = tk.Button(root, text="Pick Student", font=("Arial", 14), command=pick_student)
button.pack(pady=10)

reset_button = tk.Button(root, text="Reset List", font=("Arial", 12),
                         command=lambda: reset_list())
reset_button.pack(pady=10)

def reset_list():
    global available_students
    available_students = students.copy()
    save_data()
    name_label.config(text="Reset done")

root.mainloop()