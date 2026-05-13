import tkinter as tk
from tkinter import filedialog

def open_file():
    filename = filedialog.askopenfilename(title="Выберите файл")
    label.config(text=f"Выбран файл: {filename}")

# Создаем основное окно
root = tk.Tk()
root.title("Выбор файла")
root.geometry("400x120")

# Кнопка для выбора файла
button = tk.Button(root, text="Выбрать файл", command=open_file, font=("Arial", 12))
button.pack(pady=10)

# Метка для отображения выбранного пути
label = tk.Label(root, text="Выберите файл для отображения пути", font=("Arial", 11), wraplength=380)
label.pack(pady=5)

# Запускаем основной цикл
root.mainloop()
