import tkinter as tk

def button_click(symbol):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(tk.END, current + symbol)

def clear():
    entry.delete(0, tk.END)

def backspace():
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(tk.END, current[:-1])

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(result))
    except Exception:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Ошибка")

root = tk.Tk()
root.title("Задание 8 - Калькулятор")
root.resizable(False, False)

entry = tk.Entry(root, width=20, font=("Arial", 18), bd=8, relief="sunken", justify="right")
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

buttons = [
    ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3),
    ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3),
    ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
    ("0", 4, 0), (".", 4, 1), ("=", 4, 2), ("+", 4, 3),
]

for (text, row, col) in buttons:
    if text == "=":
        btn = tk.Button(root, text=text, width=5, height=2, font=("Arial", 14),
                        bg="#4CAF50", fg="white", command=calculate)
    elif text in ("+", "-", "*", "/"):
        btn = tk.Button(root, text=text, width=5, height=2, font=("Arial", 14),
                        bg="#FF9800", fg="white", command=lambda t=text: button_click(t))
    else:
        btn = tk.Button(root, text=text, width=5, height=2, font=("Arial", 14),
                        command=lambda t=text: button_click(t))
    btn.grid(row=row, column=col, padx=2, pady=2)

btn_c = tk.Button(root, text="C", width=5, height=2, font=("Arial", 14),
                  bg="#f44336", fg="white", command=clear)
btn_c.grid(row=5, column=0, padx=2, pady=2)

btn_back = tk.Button(root, text="⌫", width=5, height=2, font=("Arial", 14),
                     bg="#9E9E9E", fg="white", command=backspace)
btn_back.grid(row=5, column=1, columnspan=3, padx=2, pady=2, sticky="we")

root.mainloop()
