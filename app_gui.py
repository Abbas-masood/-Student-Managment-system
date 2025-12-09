import tkinter as tk
from tkinter import messagebox
from storage import save_student_data, load_student_data
from student import students

def submit_data():
    name = name_entry.get()
    try:
        roll = int(roll_entry.get())
        mark = int(mark_entry.get())
        student = students(name, roll, mark)
        save_student_data(student)
        messagebox.showinfo("Success", "Student data saved successfully!")
        name_entry.delete(0, tk.END)
        roll_entry.delete(0, tk.END)
        mark_entry.delete(0, tk.END)
    except ValueError:
        messagebox.showerror("Error", "Roll and Mark must be integers.")

def view_data():
    load_student_data()

def exit_app():
    root.destroy()

root = tk.Tk()
root.title("Student Data Entry")
root.geometry("300x250")

# Labels and Entries
tk.Label(root, text="Name").pack()
name_entry = tk.Entry(root)
name_entry.pack()

tk.Label(root, text="Roll").pack()
roll_entry = tk.Entry(root)
roll_entry.pack()

tk.Label(root, text="Mark").pack()
mark_entry = tk.Entry(root)
mark_entry.pack()

# Buttons
tk.Button(root, text="Submit", command=submit_data).pack(pady=5)
tk.Button(root, text="View Data", command=view_data).pack(pady=5)
tk.Button(root, text="Exit", command=exit_app).pack(pady=5)

root.mainloop()
