import tkinter as tk

prev_x = None
prev_y = None

def start_draw(event):
    global prev_x, prev_y
    prev_x, prev_y = event.x, event.y

def draw(event):
    global prev_x, prev_y
    if prev_x is not None and prev_y is not None:
        color = color_var.get()
        width = size_scale.get()
        canvas.create_line(prev_x, prev_y, event.x, event.y,
                           fill=color, width=width, capstyle="round", smooth=True)
    prev_x, prev_y = event.x, event.y

def stop_draw(event):
    global prev_x, prev_y
    prev_x, prev_y = None, None

def clear_canvas():
    canvas.delete("all")

root = tk.Tk()
root.title("Задание 14 - Рисование")

# Панель управления
controls = tk.Frame(root)
controls.pack(pady=5)

tk.Label(controls, text="Цвет:", font=("Arial", 11)).pack(side="left", padx=5)
color_var = tk.StringVar(value="black")
colors = [("Чёрный", "black"), ("Красный", "red"), ("Синий", "blue"),
          ("Зелёный", "green"), ("Оранжевый", "orange")]
for name, val in colors:
    tk.Radiobutton(controls, text=name, variable=color_var, value=val,
                   font=("Arial", 10)).pack(side="left")

tk.Label(controls, text="  Толщина:", font=("Arial", 11)).pack(side="left", padx=5)
size_scale = tk.Scale(controls, from_=1, to=15, orient="horizontal", length=100)
size_scale.set(3)
size_scale.pack(side="left")

btn_clear = tk.Button(controls, text="Очистить", command=clear_canvas,
                      bg="#f44336", fg="white", font=("Arial", 11))
btn_clear.pack(side="left", padx=10)

canvas = tk.Canvas(root, width=600, height=450, bg="white", cursor="crosshair")
canvas.pack(padx=10, pady=5)

canvas.bind("<ButtonPress-1>", start_draw)
canvas.bind("<B1-Motion>", draw)
canvas.bind("<ButtonRelease-1>", stop_draw)

root.mainloop()
