import tkinter as tk
from tkinter import messagebox as mb
from datetime import datetime as dt

def launch_calculator():
    welcome_window.destroy()

    root = tk.Tk()
    root.title("🎈 ChronoBirth: Age Calculator")
    root.geometry("420x320")
    root.configure(bg="#fff3e0")

    def calculate_age():
        try:
            dob_str = dob_entry.get()
            dob = dt.strptime(dob_str, "%d-%m-%Y")
            today = dt.today()

            age_years = today.year - dob.year
            if (today.month, today.day) < (dob.month, dob.day):
                age_years -= 1

            past_birthday = dob.replace(year=today.year)
            if (today.month, today.day) < (dob.month, dob.day):
                past_birthday = dob.replace(year=today.year - 1)

            delta = today - past_birthday
            age_months = delta.days // 30
            age_days = delta.days % 30

            name = name_entry.get()
            if (today.month, today.day) == (dob.month, dob.day):
                result_label.config(
                    text=f"🎉 Happy Birthday, {name}! 🎂\nYou're now {age_years} years old!\nEnjoy your special day! 🎈🎊",
                    fg="#d84315"
                )
            else:
                result_label.config(
                    text=f"🧮 Hey {name}, you are:\n{age_years} years, {age_months} months, and {age_days} days old!",
                    fg="#6a1b9a"
                )
        except ValueError:
            mb.showerror("Oops!", "Please enter date in DD-MM-YYYY format")

    tk.Label(root, text="Welcome to ChronoBirth 👋", bg="#fff3e0", fg="#6a1b9a", font=("Comic Sans MS", 16, "bold")).pack(pady=(10, 0))
    tk.Label(root, text="Enter your name:", bg="#fff3e0", fg="#4e342e", font=("Comic Sans MS", 10)).pack(pady=(10, 0))
    name_entry = tk.Entry(root, width=25, bg="#ffffff", fg="#000000", font=("Comic Sans MS", 10))
    name_entry.insert(0, "Ritesh")
    name_entry.pack()

    tk.Label(root, text="Enter your Date of Birth (DD-MM-YYYY):", bg="#fff3e0", fg="#4e342e", font=("Comic Sans MS", 10)).pack(pady=(10, 5))
    dob_entry = tk.Entry(root, width=25, bg="#ffffff", fg="#000000", font=("Comic Sans MS", 10))
    dob_entry.pack()

    tk.Button(
        root,
        text="🎯 Calculate My Age",
        command=calculate_age,
        bg="#ff9800",
        fg="white",
        font=("Comic Sans MS", 10, "bold"),
        relief="flat",
        activebackground="#fb8c00"
    ).pack(pady=15)

    result_label = tk.Label(root, text="", bg="#fff3e0", font=("Comic Sans MS", 12))
    result_label.pack()

    root.mainloop()

# Welcome Screen
welcome_window = tk.Tk()
welcome_window.title("ChronoBirth")
welcome_window.geometry("400x250")
welcome_window.configure(bg="#ede7f6")

tk.Label(welcome_window, text="🎉 Welcome to ChronoBirth!", bg="#ede7f6", fg="#4a148c", font=("Georgia", 16, "bold")).pack(pady=(40, 10))
tk.Label(welcome_window, text="Your friendly age & birthday companion", bg="#ede7f6", fg="#6a1b9a", font=("Georgia", 12)).pack(pady=(0, 20))

tk.Button(
    welcome_window,
    text="🚀 Start",
    command=launch_calculator,
    bg="#7e57c2",
    fg="white",
    font=("Georgia", 12, "bold"),
    relief="flat",
    activebackground="#673ab7"
).pack()

welcome_window.mainloop()