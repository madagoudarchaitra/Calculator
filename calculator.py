import tkinter as tk
import math

# Create main window
root = tk.Tk()
root.title("Scientific Calculator")
root.geometry("400x600")
root.config(bg="#2c3e50")  # Background color

# Equation variable
equation = tk.StringVar()

# Entry field for input/output
entry_field = tk.Entry(
    root, textvariable=equation, font=("Arial", 20, "bold"),
    bg="#ecf0f1", fg="#2c3e50", bd=10, insertwidth=2, width=15, borderwidth=5, justify="right"
)
entry_field.grid(row=0, column=0, columnspan=4, pady=20)

# Function to insert text into entry
def press(num):
    equation.set(equation.get() + str(num))

# Function to evaluate expression
def equalpress():
    try:
        total = str(eval(equation.get()))
        equation.set(total)
    except:
        equation.set("Error")

# Function to clear screen
def clear():
    equation.set("")

# Function to delete last character
def delete():
    current = equation.get()
    equation.set(current[:-1])

# --- Scientific functions ---
def sin_func():
    try:
        value = float(equation.get())
        equation.set(str(round(math.sin(math.radians(value)), 6)))
    except:
        equation.set("Error")

def cos_func():
    try:
        value = float(equation.get())
        equation.set(str(round(math.cos(math.radians(value)), 6)))
    except:
        equation.set("Error")

def tan_func():
    try:
        value = float(equation.get())
        equation.set(str(round(math.tan(math.radians(value)), 6)))
    except:
        equation.set("Error")

def sqrt_func():
    try:
        value = float(equation.get())
        equation.set(str(round(math.sqrt(value), 6)))
    except:
        equation.set("Error")

def log_func():
    try:
        value = float(equation.get())
        equation.set(str(round(math.log10(value), 6)))
    except:
        equation.set("Error")

def ln_func():
    try:
        value = float(equation.get())
        equation.set(str(round(math.log(value), 6)))
    except:
        equation.set("Error")

def power_func():
    try:
        equation.set(equation.get() + "**")
    except:
        equation.set("Error")

# Button style
btn_color = "#34495e"
btn_text_color = "#ecf0f1"
btn_font = ("Arial", 14, "bold")

# --- Button Layout ---
buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('+', 4, 2), ('=', 4, 3)
]

# Create numeric and operator buttons
for (text, row, col) in buttons:
    action = lambda x=text: press(x)
    if text == "=":
        tk.Button(root, text=text, bg="#16a085", fg="white", font=btn_font,
                  command=equalpress, height=2, width=6).grid(row=row, column=col, padx=5, pady=5)
    else:
        tk.Button(root, text=text, bg=btn_color, fg=btn_text_color, font=btn_font,
                  command=action, height=2, width=6).grid(row=row, column=col, padx=5, pady=5)

# --- Scientific and Special Buttons ---
sci_buttons = [
    ('sin', sin_func), ('cos', cos_func), ('tan', tan_func), ('√', sqrt_func),
    ('log', log_func), ('ln', ln_func), ('xⁿ', power_func), ('DEL', delete),
    ('C', clear)
]

row, col = 5, 0
for (text, func) in sci_buttons:
    tk.Button(root, text=text, bg="#8e44ad", fg="white", font=btn_font,
              command=func, height=2, width=6).grid(row=row, column=col, padx=5, pady=5)
    col += 1
    if col > 3:
        col = 0
        row += 1

root.mainloop()