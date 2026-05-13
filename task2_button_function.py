import tkinter as tk

def change_text():
    label.config(text="Кнопка нажата!")

root = tk.Tk()
root.title("Задание 2 - Кнопка с функцией")

label = tk.Label(root, text="Привет, мир!", font=("Arial", 14))
label.pack(pady=10)

button = tk.Button(root, text="Нажми меня", command=change_text, font=("Arial", 12))
button.pack(pady=10)

root.mainloop()
