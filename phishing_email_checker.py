"""A simple keyword-based email text review tool."""
import tkinter as tk
from tkinter import messagebox

KEYWORDS = (
    "urgent", "password", "verify", "bank", "account", "click",
    "login", "update", "security", "suspended", "payment"
)

def check_email() -> None:
    content = email_box.get("1.0", tk.END).casefold()
    matches = [word for word in KEYWORDS if word in content]

    if matches:
        result.config(
            text="Review this message carefully.\nMatched terms: " + ", ".join(matches),
            fg="#b45309",
        )
    else:
        result.config(
            text="No selected keywords found. This does not mean the email is safe.",
            fg="#166534",
        )

def main() -> None:
    global email_box, result
    window = tk.Tk()
    window.title("Email Text Checker")
    window.geometry("560x420")

    tk.Label(window, text="Paste email text to review", font=("Arial", 13, "bold")).pack(pady=12)
    email_box = tk.Text(window, height=13, wrap="word")
    email_box.pack(fill="both", expand=True, padx=16)
    tk.Button(window, text="Review text", command=check_email).pack(pady=12)
    result = tk.Label(window, text="Results will appear here.", wraplength=510)
    result.pack(pady=8)
    tk.Label(
        window,
        text="Educational keyword demo only — not a phishing detector.",
        fg="gray",
    ).pack(pady=8)
    window.mainloop()

if __name__ == "__main__":
    main()
