import tkinter as tk
from tkinter import ttk, messagebox
import random
import string
import pyperclip
from datetime import datetime

# ------------------ Password Generator ------------------ #

def generate_password():
    try:
        length = int(length_var.get())

        if length < 4:
            messagebox.showerror("Error", "Password length must be at least 4")
            return

        chars = ""

        if letters_var.get():
            chars += string.ascii_letters

        if numbers_var.get():
            chars += string.digits

        if symbols_var.get():
            chars += string.punctuation

        if exclude_var.get():
            for ch in "0OIl1":
                chars = chars.replace(ch, "")

        if not chars:
            messagebox.showerror("Error", "Select at least one character type")
            return

        password = ''.join(random.choice(chars) for _ in range(length))

        password_entry.delete(0, tk.END)
        password_entry.insert(0, password)

        update_strength(password)

        timestamp = datetime.now().strftime("%H:%M:%S")
        history_box.insert(
            tk.END,
            f"[{timestamp}] {password}\n"
        )

    except ValueError:
        messagebox.showerror("Error", "Enter valid length")


# ------------------ Strength Checker ------------------ #

def update_strength(password):
    score = 0

    if len(password) >= 8:
        score += 1

    if len(password) >= 12:
        score += 1

    if any(c.isdigit() for c in password):
        score += 1

    if any(c in string.punctuation for c in password):
        score += 1

    if any(c.isupper() for c in password):
        score += 1

    if score <= 2:
        strength_label.config(text="Weak", fg="red")
    elif score <= 4:
        strength_label.config(text="Medium", fg="orange")
    else:
        strength_label.config(text="Strong", fg="green")


# ------------------ Clipboard ------------------ #

def copy_password():
    password = password_entry.get()

    if password:
        pyperclip.copy(password)
        messagebox.showinfo("Copied", "Password copied to clipboard")


# ------------------ Save History ------------------ #

def save_history():
    data = history_box.get("1.0", tk.END)

    with open("password_history.txt", "w", encoding="utf-8") as file:
        file.write(data)

    messagebox.showinfo(
        "Saved",
        "Password history saved successfully"
    )


# ------------------ GUI ------------------ #

root = tk.Tk()
root.title("Secure Password Generator")
root.geometry("650x600")
root.resizable(False, False)

title = tk.Label(
    root,
    text="Secure Password Generator",
    font=("Arial", 20, "bold")
)
title.pack(pady=15)

# Length

length_frame = tk.Frame(root)
length_frame.pack(pady=10)

tk.Label(
    length_frame,
    text="Password Length:"
).pack(side=tk.LEFT)

length_var = tk.StringVar(value="12")

length_entry = ttk.Entry(
    length_frame,
    textvariable=length_var,
    width=10
)
length_entry.pack(side=tk.LEFT, padx=10)

# Options

letters_var = tk.BooleanVar(value=True)
numbers_var = tk.BooleanVar(value=True)
symbols_var = tk.BooleanVar(value=True)
exclude_var = tk.BooleanVar()

options_frame = tk.LabelFrame(
    root,
    text="Options",
    padx=10,
    pady=10
)
options_frame.pack(pady=10)

tk.Checkbutton(
    options_frame,
    text="Letters",
    variable=letters_var
).pack(anchor="w")

tk.Checkbutton(
    options_frame,
    text="Numbers",
    variable=numbers_var
).pack(anchor="w")

tk.Checkbutton(
    options_frame,
    text="Symbols",
    variable=symbols_var
).pack(anchor="w")

tk.Checkbutton(
    options_frame,
    text="Exclude Similar Characters (0,O,I,l,1)",
    variable=exclude_var
).pack(anchor="w")

# Generate Button

generate_btn = tk.Button(
    root,
    text="Generate Password",
    font=("Arial", 12, "bold"),
    command=generate_password
)
generate_btn.pack(pady=15)

# Password Display

password_entry = ttk.Entry(
    root,
    font=("Arial", 14),
    width=40
)
password_entry.pack(pady=10)

# Copy Button

copy_btn = tk.Button(
    root,
    text="Copy Password",
    command=copy_password
)
copy_btn.pack()

# Strength

strength_title = tk.Label(
    root,
    text="Password Strength:",
    font=("Arial", 11, "bold")
)
strength_title.pack(pady=(15, 0))

strength_label = tk.Label(
    root,
    text="Not Generated",
    font=("Arial", 12)
)
strength_label.pack()

# History

history_frame = tk.LabelFrame(
    root,
    text="Password History",
    padx=10,
    pady=10
)
history_frame.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=20
)

history_box = tk.Text(
    history_frame,
    height=10
)
history_box.pack(fill="both", expand=True)

# Save Button

save_btn = tk.Button(
    root,
    text="Save History",
    command=save_history
)
save_btn.pack(pady=10)

root.mainloop()