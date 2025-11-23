import tkinter as tk
from math import sqrt

# --- Main window ---
window = tk.Tk()
window.title("JSI Calculator")
window.resizable(width=False, height=False)

# --- Global state flag ---
just_calculated = False   # Tracks if last action was "="

# --- Display Variable ---
display_var = tk.StringVar()
display_var.set("")
entry = tk.Entry(
    window, textvariable=display_var, font=('Arial', 24), width=20, bd=2,
    relief="solid", justify="right", state='readonly'
)
entry.grid(row=0, column=0, columnspan=5, padx=5, pady=5)

# --- Functions ---
def enable_buttons(state):
    for btn in calculator_buttons_list:
        btn['state'] = tk.NORMAL if state else tk.DISABLED

def turn_on():
    global just_calculated
    display_var.set("0")
    just_calculated = False
    enable_buttons(True)

def turn_off():
    display_var.set("")
    enable_buttons(False)

def click_button(value):
    """Handle number and operator button clicks."""
    global just_calculated

    current = display_var.get()

    # If last action was '=', and now user presses a number → start new number
    if just_calculated and value.isdigit():
        display_var.set(value)
        just_calculated = False
        return

    # If last action was '=', and user presses operator → continue expression
    if just_calculated and value in "+-*/":
        display_var.set(current + value)
        just_calculated = False
        return
    
    # Prevent operator spam (no two operators in a row)
    if value in "+-*/":
        if current == "" or current[-1] in "+-*/":
            return
        
    # Block decimal immediately after operator    
    if value == '.':
        import re
        if current == "" or current[-1] in "+-*/":
            return
        
        last_number = re.split(r'[+\-*/]', current)[-1]
        if '.' in last_number:
            return  # disallow multiple decimals
        
    # Normal behavior (no just_calculated)
    if current == "0" and value.isdigit():
        display_var.set(value)
    else:
        display_var.set(current + value)

def clear_entry():
    global just_calculated
    display_var.set("0")
    just_calculated = False

def backspace():
    global just_calculated
    current = display_var.get()
    if len(current) > 1:
        display_var.set(current[:-1])
    else:
        display_var.set("0")
    just_calculated = False

def calculate():
    """Evaluate expression."""
    global just_calculated
    try:
        result = eval(display_var.get())
        display_var.set(str(result))
        just_calculated = True   # Mark calculation finished
    except:
        display_var.set("Error")
        just_calculated = True

def square_root():
    global just_calculated
    try:
        value = float(display_var.get())
        display_var.set(str(round(sqrt(value), 8)))
        just_calculated = True
    except:
        display_var.set("Error")
        just_calculated = True

def square():
    global just_calculated
    try:
        value = float(display_var.get())
        display_var.set(str(round(value ** 2, 8)))
        just_calculated = True
    except:
        display_var.set("Error")
        just_calculated = True

def percentage():
    global just_calculated
    try:
        value = float(display_var.get())
        display_var.set(str(value / 100))
        just_calculated = True
    except:
        display_var.set("Error")
        just_calculated = True

# --- Buttons ---
calculator_buttons_list = []

buttons = [
    ('C', 1, 2, clear_entry), ('←', 1, 3, backspace), ('/', 1, 4, lambda: click_button('/')),
    ('7', 2, 0, lambda: click_button('7')), ('8', 2, 1, lambda: click_button('8')), ('9', 2, 2, lambda: click_button('9')),
    ('*', 2, 3, lambda: click_button('*')), ('√', 2, 4, square_root),

    ('4', 3, 0, lambda: click_button('4')), ('5', 3, 1, lambda: click_button('5')), ('6', 3, 2, lambda: click_button('6')),
    ('-', 3, 3, lambda: click_button('-')), ('x²', 3, 4, square),

    ('1', 4, 0, lambda: click_button('1')), ('2', 4, 1, lambda: click_button('2')), ('3', 4, 2, lambda: click_button('3')),
    ('+', 4, 3, lambda: click_button('+')), ('%', 4, 4, percentage),

    ('0', 5, 0, lambda: click_button('0')), ('.', 5, 1, lambda: click_button('.')),
    ('=', 5, 2, calculate)
]

for (text, row, col, cmd) in buttons:
    btn = tk.Button(window, text=text, width=5, height=2, font=('Arial', 18), command=cmd)
    btn.grid(row=row, column=col, padx=5, pady=5)
    calculator_buttons_list.append(btn)

# ON/OFF Buttons
on_button = tk.Button(window, text='ON', width=5, height=2, font=('Arial', 18), command=turn_on)
on_button.grid(row=1, column=0, padx=5, pady=5)

off_button = tk.Button(window, text='OFF', width=5, height=2, font=('Arial', 18), command=turn_off)
off_button.grid(row=1, column=1, padx=5, pady=5)

# Start OFF
enable_buttons(False)

window.mainloop()