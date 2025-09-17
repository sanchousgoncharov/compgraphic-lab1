import tkinter as tk
import math

functions = {
    "sin(x)": lambda x: math.sin(x),
    "x^2": lambda x: x**2,
    "cos(x)": lambda x: math.cos(x),
    "tanh(x)": lambda x: math.tanh(x),
}

class GraphApp:
    def __init__(self, root):
        self.root = root
        self.root.title("График функции")
        
        # Тут создается поле для выбора функции
        self.var_func = tk.StringVar(value="sin(x)")
        self.menu = tk.OptionMenu(root, self.var_func, *functions.keys(), command=self.update_graph)
        self.menu.pack(fill=tk.X)

        # Тут создаем поле для отрисовки точек
        self.canvas = tk.Canvas(root, bg="white")
        self.canvas.pack(fill=tk.BOTH, expand=True)

        # Тут задаем диапазон значений
        self.x_min, self.x_max = -10, 10

        # Тут прописываем возможность изменения окна (привязываем события)
        self.canvas.bind("<Configure>", lambda event: self.update_graph())

        self.update_graph()

    def update_graph(self, *args):
        # Тут очищаем канвас при выборе новой функции
        self.canvas.delete("all")

        # Тут текущая высота и ширина окна
        w = self.canvas.winfo_width()
        h = self.canvas.winfo_height()

        if w < 2 or h < 2:
            return

        # Тут выбираем функцию по ключу из заданного списка
        chosen_func = self.var_func.get()
        func = functions[chosen_func]

        step = (self.x_max - self.x_min) / w
        points = []

        y_values = []
        for i in range(w):
            x = self.x_min + i * step
            y = func(x)
            y_values.append(y)

        y_min, y_max = min(y_values), max(y_values)

        # Добавляем отступы сверху и снизу (10%)
        y_range = y_max - y_min
        y_min -= 0.1 * y_range
        y_max += 0.1 * y_range

        # Тут нормализуем y и переводим в экранную координату
        for i, y in enumerate(y_values):
            screen_x = i
            screen_y = h - int((y - y_min) / (y_max - y_min) * h)
            points.append((screen_x, screen_y))

        # Тут рисуем ось координат
        if 0 >= self.x_min and 0 <= self.x_max:
            x0 = int((0 - self.x_min) / (self.x_max - self.x_min) * w)
            self.canvas.create_line(x0, 0, x0, h, fill="gray")

        if 0 >= y_min and 0 <= y_max:
            y0 = h - int((0 - y_min) / (y_max - y_min) * h)
            self.canvas.create_line(0, y0, w, y0, fill="gray")

        # Тут выводим график
        for i in range(1, len(points)):
            self.canvas.create_line(points[i-1], points[i], fill="blue")


if __name__ == "__main__":
    root = tk.Tk()
    app = GraphApp(root)
    root.mainloop()
