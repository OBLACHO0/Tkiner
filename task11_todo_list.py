import tkinter as tk
from tkinter import messagebox

def add_task():
    task = entry.get().strip()
    if task:
        listbox.insert(tk.END, task)
        entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Внимание", "Введите текст задачи!")

def delete_task():
    selected = listbox.curselection()
    if selected:
        listbox.delete(selected)
    else:
        messagebox.showwarning("Внимание", "Выберите задачу для удаления!")

root = tk.Tk()
root.title("Задание 11 - Список дел")
root.geometry("400x400")

tk.Label(root, text="Список дел", font=("Arial", 16, "bold")).pack(pady=10)

frame_input = tk.Frame(root)
frame_input.pack(pady=5)

entry = tk.Entry(frame_input, width=25, font=("Arial", 12))
entry.pack(side="left", padx=5)

btn_add = tk.Button(frame_input, text="Добавить", font=("Arial", 11),
                    bg="#4CAF50", fg="white", command=add_task)
btn_add.pack(side="left")

listbox = tk.Listbox(root, width=40, height=12, font=("Arial", 12))
listbox.pack(pady=10)

btn_delete = tk.Button(root, text="Удалить выбранное", font=("Arial", 11),
                       bg="#f44336", fg="white", command=delete_task)
btn_delete.pack(pady=5)

root.mainloop()
