import tkinter as tk

def on_start():
    status_label.config(text="Мир загружен! Приложение работает.")

root = tk.Tk()
root.title("TTF World")
root.geometry("420x260")
root.resizable(False, False)

title_label = tk.Label(root, text="Добро пожаловать в TTF World", font=("Arial", 14, "bold"))
title_label.pack(pady=30)

status_label = tk.Label(root, text="Нажмите кнопку для запуска", font=("Arial", 10))
status_label.pack(pady=10)

start_btn = tk.Button(root, text="Запустить", width=18, height=2, command=on_start)
start_btn.pack(pady=20)

root.mainloop()
