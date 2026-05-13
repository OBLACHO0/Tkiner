import tkinter as tk
from tkinter import filedialog, messagebox

def save_file():
    content = text_area.get("1.0", tk.END)
    filename = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Текстовые файлы", "*.txt"), ("Все файлы", "*.*")]
    )
    if filename:
        with open(filename, "w", encoding="utf-8") as f:
            f.write(content)
        messagebox.showinfo("Сохранено", f"Файл сохранён:\n{filename}")

root = tk.Tk()
root.title("Задание 12 - Текстовый редактор")
root.geometry("500x400")

tk.Label(root, text="Редактор текста", font=("Arial", 14, "bold")).pack(pady=5)

text_area = tk.Text(root, font=("Arial", 12), wrap="word", width=55, height=18)
text_area.pack(padx=10, pady=5)
text_area.insert("1.0", "Введите текст здесь...")

btn_save = tk.Button(root, text="Сохранить в файл", font=("Arial", 12),
                     bg="#2196F3", fg="white", command=save_file)
btn_save.pack(pady=8)

root.mainloop()
