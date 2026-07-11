import tkinter as tk
from tkinter import messagebox
import re

# -----------------------------
# Function to Analyze Message
# -----------------------------
def analyze_message():
    text = input_box.get("1.0", tk.END).strip()

    if text == "":
        messagebox.showwarning("Warning", "Please enter an email or message.")
        return

    score = 0
    red_flags = []

    # Suspicious Keywords
    keywords = [
        "urgent", "verify", "password", "bank", "winner",
        "prize", "lottery", "claim", "click here",
        "account suspended", "login", "gift", "free",
        "limited time", "update now"
    ]

    for word in keywords:
        if word.lower() in text.lower():
            score += 1
            red_flags.append(f"• Suspicious keyword: '{word}'")

    # Detect Links
    if re.search(r"(http|https)://", text):
        score += 2
        red_flags.append("• Contains a suspicious link")

    # Detect Email Address
    if re.search(r"\S+@\S+\.\S+", text):
        red_flags.append("• Contains an email address")

    # Urgency Detection
    urgency = ["immediately", "now", "today", "within 24 hours"]
    for word in urgency:
        if word.lower() in text.lower():
            score += 1
            red_flags.append(f"• Urgent language detected: '{word}'")

    # Result
    if score >= 3:
        result = " PHISHING DETECTED!\n\n"
        result += "Reasons:\n"
        result += "\n".join(red_flags)
        result += "\n\nExplanation:\n"
        result += "This message contains suspicious links, urgent language, or phishing keywords. It may attempt to steal personal information."
    else:
        result = " This message appears safer.\n\n"
        if red_flags:
            result += "However, note:\n"
            result += "\n".join(red_flags)
        else:
            result += "No major phishing indicators were found."

    output_box.config(state="normal")
    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, result)
    output_box.config(state="disabled")


# -----------------------------
# Clear Function
# -----------------------------
def clear_text():
    input_box.delete("1.0", tk.END)
    output_box.config(state="normal")
    output_box.delete("1.0", tk.END)
    output_box.config(state="disabled")


# -----------------------------
# Main Window
# -----------------------------
root = tk.Tk()
root.title("Phishing Awareness Analysis")
root.geometry("750x650")
root.config(bg="#eaf7ea")

title = tk.Label(
    root,
    text="Phishing Awareness Analysis",
    font=("Arial", 22, "bold"),
    bg="#eaf7ea",
    fg="darkgreen"
)
title.pack(pady=15)

instruction = tk.Label(
    root,
    text="Paste an Email or Message Below:",
    font=("Arial", 14),
    bg="#eaf7ea"
)
instruction.pack()

input_box = tk.Text(root, height=10, width=80, font=("Arial", 11))
input_box.pack(pady=10)

button_frame = tk.Frame(root, bg="#eaf7ea")
button_frame.pack()

analyze_btn = tk.Button(
    button_frame,
    text="Analyze",
    font=("Arial", 12, "bold"),
    bg="green",
    fg="white",
    command=analyze_message
)
analyze_btn.grid(row=0, column=0, padx=10)

clear_btn = tk.Button(
    button_frame,
    text="Clear",
    font=("Arial", 12, "bold"),
    bg="red",
    fg="white",
    command=clear_text
)
clear_btn.grid(row=0, column=1, padx=10)

output_label = tk.Label(
    root,
    text="Analysis Result:",
    font=("Arial", 14),
    bg="#eaf7ea"
)
output_label.pack(pady=10)

output_box = tk.Text(root, height=14, width=80, font=("Arial", 11))
output_box.pack()
output_box.config(state="disabled")

footer = tk.Label(
    root,
    text="Skills: Threat Analysis | Cybersecurity Awareness | Security Thinking",
    font=("Arial", 10),
    bg="#eaf7ea",
    fg="gray"
)
footer.pack(pady=15)

root.mainloop()