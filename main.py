import re
import tkinter as tk
from tkinter import messagebox

# Function to check password strength
def check_password_strength(password):
    score = 0
    feedback = []

    # Length Check
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Password should be at least 8 characters long.")

    # Uppercase Check
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter.")

    # Lowercase Check
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter.")

    # Number Check
    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Add at least one number.")

    # Special Character Check
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("Add at least one special character.")

    # Strength Levels
    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, feedback

# GUI Function
def analyze_password():
    password = entry.get()

    if not password:
        messagebox.showwarning("Input Error", "Please enter a password.")
        return

    strength, feedback = check_password_strength(password)

    result_label.config(text=f"Strength: {strength}")

    if feedback:
        feedback_text.set("\n".join(feedback))
    else:
        feedback_text.set("Excellent Password!")

# Main Window
root = tk.Tk()
root.title("Password Strength Analyzer")
root.geometry("400x350")

title = tk.Label(root, text="Password Strength Analyzer", font=("Arial", 16))
title.pack(pady=10)

entry_label = tk.Label(root, text="Enter Password:")
entry_label.pack()

entry = tk.Entry(root, width=30, show="*")
entry.pack(pady=5)

analyze_button = tk.Button(root, text="Analyze Password", command=analyze_password)
analyze_button.pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 14))
result_label.pack()

feedback_text = tk.StringVar()
feedback_label = tk.Label(root, textvariable=feedback_text, wraplength=300, justify="left")
feedback_label.pack(pady=10)

root.mainloop()
