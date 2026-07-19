import tkinter as tk
from tkinter import messagebox
import random
import string

def generate_password():
    try:
        length = int(length_entry.get())

        if length <= 0:
            raise ValueError

    except:
        messagebox.showerror("Error", "Enter a valid password length!")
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
        messagebox.showwarning("Warning", "Select at least one character type!")
        return

    password = "".join(random.choice(characters) for _ in range(length))

    result.config(state="normal")
    result.delete(0, tk.END)
    result.insert(0, password)
    result.config(state="readonly")


def copy_password():
    root.clipboard_clear()
    root.clipboard_append(result.get())
    messagebox.showinfo("Copied", "Password copied to clipboard!")


root = tk.Tk()
root.title("Password Generator")
root.geometry("420x470")
root.config(bg="#d8b4fe")

title = tk.Label(
    root,
    text="🔐 Password Generator",
    font=("Arial",20,"bold"),
    bg="#d8b4fe"
)
title.pack(pady=15)

tk.Label(
    root,
    text="Password Length",
    font=("Arial",12),
    bg="#d8b4fe"
).pack()

length_entry = tk.Entry(
    root,
    font=("Arial",12),
    justify="center"
)
length_entry.pack(pady=8)

upper_var = tk.BooleanVar(value=True)
lower_var = tk.BooleanVar(value=True)
number_var = tk.BooleanVar(value=True)
symbol_var = tk.BooleanVar(value=True)

tk.Checkbutton(root,text="Uppercase Letters",variable=upper_var,bg="#d8b4fe").pack(anchor="w",padx=90)

tk.Checkbutton(root,text="Lowercase Letters",variable=lower_var,bg="#d8b4fe").pack(anchor="w",padx=90)

tk.Checkbutton(root,text="Numbers",variable=number_var,bg="#d8b4fe").pack(anchor="w",padx=90)

tk.Checkbutton(root,text="Symbols",variable=symbol_var,bg="#d8b4fe").pack(anchor="w",padx=90)

tk.Button(
    root,
    text="Generate Password",
    command=generate_password,
    bg="#9333ea",
    fg="white",
    font=("Arial",11,"bold"),
    width=22
).pack(pady=15)

result = tk.Entry(
    root,
    width=30,
    font=("Arial",13),
    justify="center",
    state="readonly"
)
result.pack(pady=10)

tk.Button(
    root,
    text="📋 Copy Password",
    command=copy_password,
    bg="#7e22ce",
    fg="white",
    font=("Arial",11,"bold"),
    width=22
).pack()

root.mainloop()