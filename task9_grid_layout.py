import tkinter as tk

def button_pressed(n):
    label.config(text=f"Нажата кнопка: {n}")

root = tk.Tk()
root.title("Задание 9 - grid()")

label = tk.Label(root, text="Нажмите любую кнопку", font=("Arial", 14))
label.grid(row=0, column=0, columnspan=3, pady=15)

num = 1
for row in range(1, 4):
    for col in range(3):
        btn = tk.Button(root, text=str(num), width=8, height=3,
                        font=("Arial", 14), command=lambda n=num: button_pressed(n))
        btn.grid(row=row, column=col, padx=5, pady=5)
        num += 1

root.mainloop()
