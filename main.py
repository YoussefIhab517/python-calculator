import tkinter as tk
from tkinter import ttk
from calculator import Calculator

def onclick(calc:Calculator,label:ttk.Label,text:str):
    calc.input(text)
    if calc.first_operand is None:
        label['text']= calc.current_input
    elif calc.operator is None:
        label['text'] = str(calc.first_operand)
    else:
        label['text'] = str(calc.first_operand) + calc.operator + calc.current_input
calc = Calculator()
root = tk.Tk()
root.title("Python Calculator")
root.geometry("400x400")

# Configure grid
for column in range(4):
    root.columnconfigure(column, weight=1)

for row in range(6):
    root.rowconfigure(row, weight=1)

# Display
label = ttk.Label(root, text="Display")
label.grid(row=0, column=0, columnspan=3, sticky="nsew")

# Button layout
buttons_text = [
    ['C','/','*','Back'],
    ['7','8','9','-'],
    ['4','5','6','+'],
    ['1','2','3','='],
    ['0','.','C','=']

]

# Create buttons
buttons = []
for i, row in enumerate(buttons_text):
    for j, text in enumerate(row):
        button = ttk.Button(root, text=text,command= lambda t=text: onclick(calc,label,t))
        button.grid(
            row=i + 1,
            column=j,
            padx=3,
            pady=3,
            sticky="nsew",
        )
        buttons.append(button)
root.mainloop()