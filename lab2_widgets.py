import tkinter as tk

def show_choice():
    choice = var.get()
    label.config(text=f"Вы выбрали: {choice}")

def toggle_checkbox():
    if check_var.get() == 1:
        label.config(text="Флажок установлен")
    else:
        label.config(text="Флажок снят")

def get_input():
    input_text = entry.get()
    label.config(text=f"Введено: {input_text}")

# Создаем основное окно
root = tk.Tk()
root.title("Различные виджеты")

# Переменная для радиокнопок
var = tk.StringVar()

# Радиокнопки
radiobutton1 = tk.Radiobutton(root, text="Опция 1", variable=var, value="Опция 1", command=show_choice, font=("Arial", 12))
radiobutton1.pack(anchor="w", padx=20)

radiobutton2 = tk.Radiobutton(root, text="Опция 2", variable=var, value="Опция 2", command=show_choice, font=("Arial", 12))
radiobutton2.pack(anchor="w", padx=20)

# Флажок
check_var = tk.IntVar()
checkbutton = tk.Checkbutton(root, text="Установить флажок", variable=check_var, command=toggle_checkbox, font=("Arial", 12))
checkbutton.pack(pady=5)

# Текстовое поле
entry = tk.Entry(root, font=("Arial", 12), width=25)
entry.pack(pady=5)

# Кнопка для получения ввода
button_input = tk.Button(root, text="Получить ввод", command=get_input, font=("Arial", 12))
button_input.pack(pady=5)

# Метка для отображения информации
label = tk.Label(root, text="Выберите опцию или введите текст", font=("Arial", 12))
label.pack(pady=10)

# Запускаем основной цикл
root.mainloop()
