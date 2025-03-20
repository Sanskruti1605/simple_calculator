from tkinter import *

root = Tk()
root.title("Simple Calculator")
root.resizable(False, False)

c = Entry(root, width=35, borderwidth=5, font=("Arial", 16), justify=RIGHT)
c.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

def button_click(number):
    current = c.get()
    c.delete(0, END)
    c.insert(0, current + str(number))

def button_clear():
    c.delete(0, END)

def button_backspace():
    current = c.get()
    c.delete(0, END)
    c.insert(0, current[:-1])

def button_equal():
    try:
        result = str(eval(c.get()))
        c.delete(0, END)
        c.insert(0, result)
    except:
        c.delete(0, END)
        c.insert(0, "Error")

buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('+', 4, 2), ('←', 4, 3),
]

for text, row, col in buttons:
    Button(root, text=text, padx=40, pady=20, font=("Arial", 14),
           command=lambda t=text: button_click(t) if t != "←" else button_backspace()).grid(row=row, column=col, sticky="nsew")

Button(root, text='C', padx=40, pady=20, font=("Arial", 14), command=button_clear).grid(row=5, column=0, columnspan=2, sticky="nsew")
Button(root, text='=', padx=40, pady=20, font=("Arial", 14), command=button_equal).grid(row=5, column=2, columnspan=2, sticky="nsew")

def key_pressed(event):
    key = event.char
    if key.isdigit() or key in "+-*/().":
        button_click(key)
    elif key == "\r":
        button_equal()
    elif key == "\b":
        button_backspace()
    elif key.lower() == "c":
        button_clear()

root.bind("<Key>", key_pressed)

root.mainloop()
