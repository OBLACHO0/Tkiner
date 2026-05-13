import tkinter as tk

def toggle():
    if check_var.get() == 1:
        label.config(text="Флажок установлен ✓")
    else:
        label.config(text="Флажок снят ✗")

root = tk.Tk()
root.title("Задание 7 - Флажок")

check_var = tk.IntVar()
checkbutton = tk.Checkbutton(root, text="Установить флажок", variable=check_var,
                              command=toggle, font=("Arial", 13))
checkbutton.pack(pady=15)

label = tk.Label(root, text="Флажок снят ✗", font=("Arial", 14))
label.pack(pady=10)

root.mainloop()
