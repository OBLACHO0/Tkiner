import tkinter as tk

def show_number(n):
    label.config(text=f"Нажата кнопка №{n}")

root = tk.Tk()
root.title("Задание 3 - Множество кнопок")

label = tk.Label(root, text="Нажмите любую кнопку", font=("Arial", 14))
label.pack(pady=10)

for i in range(1, 6):
    btn = tk.Button(root, text=f"Кнопка {i}", font=("Arial", 12),
                    command=lambda n=i: show_number(n))
    btn.pack(pady=5)

root.mainloop()
