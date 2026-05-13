import tkinter as tk
from tkinter import filedialog

def open_file():
    filename = filedialog.askopenfilename(title="Выберите файл")
    if filename:
        label.config(text=f"Выбран файл:\n{filename}")
    else:
        label.config(text="Файл не выбран")

root = tk.Tk()
root.title("Задание 5 - Выбор файла")
root.geometry("400x150")

button = tk.Button(root, text="Выбрать файл", command=open_file, font=("Arial", 12))
button.pack(pady=10)

label = tk.Label(root, text="Нажмите кнопку для выбора файла", font=("Arial", 11), wraplength=380)
label.pack(pady=10)

root.mainloop()
