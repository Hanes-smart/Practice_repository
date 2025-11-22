import sqlite3
import tkinter as tk
from tkinter import ttk

def display_data():
    conn = sqlite3.connect("sample.db")
    cursor = conn.cursor()

    cursor.execute("CREATE TABLE IF NOT EXISTS students (id INTEGER PRIMARY KEY, name TEXT, grade TEXT)")
    cursor.execute("INSERT INTO students (name, grade) VALUES ('Alice','A')")
    cursor.execute("INSERT INTO students (name, grade) VALUES ('Bob','B')")
    cursor.execute("INSERT INTO students (name, grade) VALUES ('Charlie','A')")
    conn.commit()

    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()

    for row in rows:
        tree.insert("", tk.END, values=row)

    conn.close()

root = tk.Tk()
root.title("SQLite Data Viewer")

tree = ttk.Treeview(root, columns=("ID", "Name", "Grade"), show="headings")
tree.heading("ID", text="ID")
tree.heading("Name", text="Name")
tree.heading("Grade", text="Grade")
tree.pack(fill=tk.BOTH, expand=True)

btn = tk.Button(root, text="Load Data", command=display_data)
btn.pack()

root.mainloop()
