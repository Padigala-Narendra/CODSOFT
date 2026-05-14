# Simple GUI To-Do List Application using Python

from tkinter import *
from tkinter import messagebox
import os

# File name for permanent storage
file_name = "tasks.txt"

# Create main window
root = Tk()
root.title("To-Do List")
root.geometry("400x500")
root.config(bg="lightblue")

tasks = []

# Load tasks from file
if os.path.exists(file_name):
    file = open(file_name, "r")

    for line in file:
        tasks.append(line.strip())

    file.close()


# Function to save tasks
def save_tasks():
    file = open(file_name, "w")

    for task in tasks:
        file.write(task + "\n")

    file.close()


# Function to show tasks in listbox
def show_tasks():
    listbox.delete(0, END)

    count = 1

    for task in tasks:
        listbox.insert(END, str(count) + ". " + task)
        count = count + 1


# Add Task
def add_task():

    task = entry.get()

    if task == "":
        messagebox.showwarning("Warning", "Please enter a task")

    else:
        tasks.append(task)
        save_tasks()
        show_tasks()

        entry.delete(0, END)

        messagebox.showinfo("Success", "Task Added Successfully")


# Delete Task
def delete_task():

    selected = listbox.curselection()

    if selected:

        index = selected[0]

        tasks.pop(index)

        save_tasks()
        show_tasks()

        messagebox.showinfo("Success", "Task Deleted")

    else:
        messagebox.showwarning("Warning", "Select a task first")


# Update Task
def update_task():

    selected = listbox.curselection()

    if selected:

        index = selected[0]

        new_task = entry.get()

        if new_task == "":
            messagebox.showwarning("Warning", "Enter new task")

        else:
            tasks[index] = new_task

            save_tasks()
            show_tasks()

            entry.delete(0, END)

            messagebox.showinfo("Success", "Task Updated")

    else:
        messagebox.showwarning("Warning", "Select task to update")


# Heading
title = Label(root,
              text="TO-DO LIST",
              font=("Arial", 20, "bold"),
              bg="lightblue",
              fg="black")

title.pack(pady=10)

# Entry box
entry = Entry(root,
              width=30,
              font=("Arial", 14))

entry.pack(pady=10)

# Buttons
add_btn = Button(root,
                 text="Add Task",
                 width=15,
                 bg="green",
                 fg="white",
                 font=("Arial", 12),
                 command=add_task)

add_btn.pack(pady=5)

update_btn = Button(root,
                    text="Update Task",
                    width=15,
                    bg="orange",
                    fg="white",
                    font=("Arial", 12),
                    command=update_task)

update_btn.pack(pady=5)

delete_btn = Button(root,
                    text="Delete Task",
                    width=15,
                    bg="red",
                    fg="white",
                    font=("Arial", 12),
                    command=delete_task)

delete_btn.pack(pady=5)

# Listbox
listbox = Listbox(root,
                  width=35,
                  height=12,
                  font=("Arial", 12))

listbox.pack(pady=15)

# Show tasks at start
show_tasks()

# Run application
root.mainloop()