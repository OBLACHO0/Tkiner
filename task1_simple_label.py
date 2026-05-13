import tkinter as tk

root = tk.Tk()
root.title("Задание 1 - Простое окно с меткой")

label = tk.Label(root, text="Привет, мир!", font=("Arial", 16))
label.pack(pady=20)

root.mainloop()
