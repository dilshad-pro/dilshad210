import tkinter as tk

# ---------- Function ----------
def check_palindrome():
    num = entry.get()

    if not num.isdigit():
        result_label.config(text="❌ Please enter a valid number", fg="red")
        return

    if num == num[::-1]:
        result_label.config(text=f"✅ {num} is a Palindrome", fg="green")
    else:
        result_label.config(text=f"❌ {num} is NOT a Palindrome", fg="red")

def clear_all():
    entry.delete(0, tk.END)
    result_label.config(text="")

# ---------- GUI ----------
root = tk.Tk()
root.title("Palindrome Checker")
root.geometry("400x300")

# Heading
title = tk.Label(root, text="🔢 Palindrome Checker", font=("Arial", 18, "bold"))
title.pack(pady=15)

# Input Label
label = tk.Label(root, text="Enter a Number:", font=("Arial", 12))
label.pack()

# Entry Box
entry = tk.Entry(root, font=("Arial", 14), justify="center")
entry.pack(pady=10)

# Check Button
check_btn = tk.Button(root, text="Check", bg="green", fg="white",
                      font=("Arial", 12, "bold"),
                      command=check_palindrome)
check_btn.pack(pady=5)

# Result Label
result_label = tk.Label(root, text="", font=("Arial", 14, "bold"))
result_label.pack(pady=15)

# ---------- Bottom Buttons ----------
bottom_frame = tk.Frame(root)
bottom_frame.pack(side="bottom", fill="x", pady=10)

# Clear Button
clear_btn = tk.Button(bottom_frame, text="Clear", bg="red", fg="white",
                      command=clear_all)
clear_btn.pack(side="left", padx=20)

# Exit Button
exit_btn = tk.Button(bottom_frame, text="Exit", bg="blue", fg="white",
                     command=root.quit)
exit_btn.pack(side="right", padx=20)

# Run
root.mainloop()