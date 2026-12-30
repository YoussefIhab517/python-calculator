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

#style
root.configure(bg="#000000")
style = ttk.Style()
style.theme_use("clam")
style.configure(
    "Display.TLabel",
    font=("Arial", 24),
    background="#000000",
    foreground="#ffffff",
    padding=15
)
style.configure(
    "TButton",
    font=("Arial", 15),
    background="#222222",
    foreground="#ffffff",
    padding=10,
    borderwidth=0
)
style.map(
    "TButton",
    background=[("active","#55AAFF")],
    foreground=[("active","#222222")]
)

# Configure grid
for column in range(4):
    root.columnconfigure(column, weight=1)

for row in range(6):
    root.rowconfigure(row, weight=1)

# Display
label = ttk.Label(root, text="Display",style="Display.TLabel")
label.grid(row=0, column=0, columnspan=4, sticky="nsew")

# Button layout
buttons_text_r_c_span = [
    [('C',1,1),('/',1,1),('*',1,1),('Back',1,1)],
    [('7',1,1),('8',1,1),('9',1,1),('-',1,1)],
    [('4',1,1),('5',1,1),('6',1,1),('+',1,1)],
    [('1',1,1),('2',1,1),('3',1,1),('=',2,1)],
    [('0',1,2),('.',1,1)]
]
# Create buttons
buttons = []
for i,row in enumerate(buttons_text_r_c_span):
    j=0
    for text,rowspan,colspan in row:
        button = ttk.Button(root, text=text,command= lambda t=text: onclick(calc,label,t))
        button.grid(
            row=i + 1,
            column=j,
            rowspan=rowspan,
            columnspan=colspan,
            padx=5,
            pady=5,
            sticky="nsew",
        )
        buttons.append(button)
        j+=colspan
    

root.mainloop()