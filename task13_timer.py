import tkinter as tk
from datetime import datetime

def update_time():
    now = datetime.now()
    time_str = now.strftime("%H:%M:%S")
    label.config(text=time_str)
    root.after(1000, update_time)

root = tk.Tk()
root.title("Задание 13 - Часы")
root.geometry("300x150")

tk.Label(root, text="Текущее время:", font=("Arial", 14)).pack(pady=15)

label = tk.Label(root, text="", font=("Arial", 36, "bold"), fg="#2196F3")
label.pack()

update_time()
root.mainloop()
