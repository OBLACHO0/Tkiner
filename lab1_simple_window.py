import tkinter as tk

# Функция для обработки нажатия кнопки
def change_text():
    label.config(text="Кнопка нажата!")

# Создаем основное окно
root = tk.Tk()

# Устанавливаем заголовок окна
root.title("Простой интерфейс")

# Создаем метку
label = tk.Label(root, text="Привет, мир!", font=("Arial", 14))
label.pack(pady=10)

# Создаем кнопку
button = tk.Button(root, text="Нажми меня", command=change_text, font=("Arial", 12))
button.pack(pady=10)

# Запускаем основной цикл
root.mainloop()
