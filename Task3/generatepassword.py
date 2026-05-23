import tkinter as tk
from tkinter import messagebox
import random
import string
# ---------------- FUNCTION TO GENERATE PASSWORD ---------------- #
def generate_password():
    password_length = length_entry.get()
    if password_length == "":
        messagebox.showerror("Error", "Please enter password length")
        return
    try:
        password_length = int(password_length)
        if password_length < 4:
            messagebox.showwarning("Warning", "Password length should be at least 4")
            return
    except:
        messagebox.showerror("Error", "Please enter a valid number")
        return
    characters = ""
    if upper_var.get():
        characters += string.ascii_uppercase
    if lower_var.get():
        characters += string.ascii_lowercase
    if number_var.get():
        characters += string.digits
    if symbol_var.get():
        characters += string.punctuation
    if characters == "":
        messagebox.showerror("Error", "Select at least one character type")
        return
    password = ""
    for i in range(password_length):
        password += random.choice(characters)
    result_entry.delete(0, tk.END)
    result_entry.insert(0, password)
# ---------------- COPY PASSWORD FUNCTION ---------------- #
def copy_password():
    password = result_entry.get()
    if password == "":
        messagebox.showwarning("Warning", "Generate password first")
    else:
        root.clipboard_clear()
        root.clipboard_append(password)
        messagebox.showinfo("Copied", "Password copied to clipboard")
# ---------------- MAIN WINDOW ---------------- #
root = tk.Tk()
root.title("Password Generator")
root.geometry("450x450")
root.config(bg="#1e1e2f")
# ---------------- TITLE ---------------- #
title = tk.Label(
    root,
    text="PASSWORD GENERATOR",
    font=("Arial", 20, "bold"),
    bg="#1e1e2f",
    fg="white"
)
title.pack(pady=20)
# ---------------- PASSWORD LENGTH ---------------- #
length_label = tk.Label(
    root,
    text="Enter Password Length",
    font=("Arial", 12),
    bg="#1e1e2f",
    fg="white"
)
length_label.pack()
length_entry = tk.Entry(
    root,
    font=("Arial", 14),
    width=20,
    justify="center"
)
length_entry.pack(pady=10)
# ---------------- CHECKBOXES ---------------- #
upper_var = tk.BooleanVar()
lower_var = tk.BooleanVar()
number_var = tk.BooleanVar()
symbol_var = tk.BooleanVar()
upper_check = tk.Checkbutton(
    root,
    text="Include Uppercase Letters",
    variable=upper_var,
    font=("Arial", 11),
    bg="#1e1e2f",
    fg="white",
    selectcolor="#2c2c3e"
)
upper_check.pack(pady=5)
lower_check = tk.Checkbutton(
    root,
    text="Include Lowercase Letters",
    variable=lower_var,
    font=("Arial", 11),
    bg="#1e1e2f",
    fg="white",
    selectcolor="#2c2c3e"
)
lower_check.pack(pady=5)
number_check = tk.Checkbutton(
    root,
    text="Include Numbers",
    variable=number_var,
    font=("Arial", 11),
    bg="#1e1e2f",
    fg="white",
    selectcolor="#2c2c3e"
)
number_check.pack(pady=5)
symbol_check = tk.Checkbutton(
    root,
    text="Include Symbols",
    variable=symbol_var,
    font=("Arial", 11),
    bg="#1e1e2f",
    fg="white",
    selectcolor="#2c2c3e"
)
symbol_check.pack(pady=5)
# ---------------- GENERATE BUTTON ---------------- #
generate_btn = tk.Button(
    root,
    text="Generate Password",
    font=("Arial", 12, "bold"),
    bg="#4CAF50",
    fg="white",
    padx=10,
    pady=5,
    command=generate_password
)
generate_btn.pack(pady=20)
# ---------------- RESULT BOX ---------------- #
result_entry = tk.Entry(
    root,
    font=("Arial", 14, "bold"),
    width=28,
    justify="center",
    bd=3
)
result_entry.pack(pady=10)
# ---------------- COPY BUTTON ---------------- #
copy_btn = tk.Button(
    root,
    text="Copy Password",
    font=("Arial", 12, "bold"),
    bg="#2196F3",
    fg="white",
    padx=10,
    pady=5,
    command=copy_password
)
copy_btn.pack(pady=10)
# ---------------- FOOTER ---------------- #
footer = tk.Label(
    root,
    text="Python UI Password Generator",
    font=("Arial", 10),
    bg="#1e1e2f",
    fg="lightgray"
)
footer.pack(side="bottom", pady=10)
# ---------------- RUN WINDOW ---------------- #
root.mainloop()