import tkinter as tk

def show_input():
    text = entry.get()
    label.config(text=f"Вы ввели: {text}")

root = tk.Tk()
root.title("Задание 4 - Текстовое поле")

entry = tk.Entry(root, font=("Arial", 14), width=25)
entry.pack(pady=10)

button = tk.Button(root, text="Показать текст", command=show_input, font=("Arial", 12))
button.pack(pady=5)

label = tk.Label(root, text="Введите текст выше и нажмите кнопку", font=("Arial", 12))
label.pack(pady=10)

root.mainloop()
