import tkinter as tk

def show_choice():
    label.config(text=f"Вы выбрали: {var.get()}")

root = tk.Tk()
root.title("Задание 6 - Радиокнопки")

var = tk.StringVar(value="")

options = ["Опция 1", "Опция 2", "Опция 3", "Опция 4"]
for option in options:
    rb = tk.Radiobutton(root, text=option, variable=var, value=option,
                        command=show_choice, font=("Arial", 12))
    rb.pack(anchor="w", padx=20, pady=3)

label = tk.Label(root, text="Выберите одну из опций", font=("Arial", 13))
label.pack(pady=15)

root.mainloop()
