import tkinter as tk

def update_label(value):
    label.config(text=f"Значение: {value}")

root = tk.Tk()
root.title("Задание 10 - Слайдер")

tk.Label(root, text="Выберите значение:", font=("Arial", 13)).pack(pady=10)

scale = tk.Scale(root, from_=0, to=100, orient="horizontal", length=300,
                 font=("Arial", 12), command=update_label)
scale.pack(pady=10)

label = tk.Label(root, text="Значение: 0", font=("Arial", 15))
label.pack(pady=10)

root.mainloop()
