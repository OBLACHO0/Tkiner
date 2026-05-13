import tkinter as tk

def button_click(symbol):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(tk.END, current + symbol)

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(result))
    except Exception:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Ошибка")

root = tk.Tk()
root.title("Задание 15 - Калькулятор (place)")
root.geometry("260px" if False else "260x340")
root.resizable(False, False)

# Текстовое поле отображения
entry = tk.Entry(root, width=18, font=("Arial", 16), bd=6, relief="sunken", justify="right")
entry.place(x=10, y=10, width=240, height=45)

# Раскладка кнопок: (текст, x, y)
btn_w, btn_h = 55, 50
gap = 5
start_y = 65

layout = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "=", "+"],
]

for row_i, row in enumerate(layout):
    for col_i, text in enumerate(row):
        x = 10 + col_i * (btn_w + gap)
        y = start_y + row_i * (btn_h + gap)
        if text == "=":
            btn = tk.Button(root, text=text, font=("Arial", 14),
                            bg="#4CAF50", fg="white", command=calculate)
        elif text in ("+", "-", "*", "/"):
            btn = tk.Button(root, text=text, font=("Arial", 14),
                            bg="#FF9800", fg="white",
                            command=lambda t=text: button_click(t))
        else:
            btn = tk.Button(root, text=text, font=("Arial", 14),
                            command=lambda t=text: button_click(t))
        btn.place(x=x, y=y, width=btn_w, height=btn_h)

# Кнопка C
btn_c = tk.Button(root, text="C", font=("Arial", 14), bg="#f44336", fg="white", command=clear)
btn_c.place(x=10, y=start_y + 4 * (btn_h + gap), width=240, height=btn_h)

root.mainloop()
