import tkinter as tk

root = tk.Tk()
root.title("Python Calculator")
root.geometry("300x400")

# Configure grid
for column in range(4):
    root.columnconfigure(column, weight=1)

for row in range(5):
    root.rowconfigure(row, weight=1)

# Display
label = tk.Label(root, text="Display")
label.grid(row=0, column=0, columnspan=4, sticky="nsew")

# Button layout
buttons_text = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", "C", "=", "+"]
]

# Create buttons
for i, row in enumerate(buttons_text):
    for j, text in enumerate(row):
        button = tk.Button(root, text=text,)
        button.grid(
            row=i + 1,
            column=j,
            padx=3,
            pady=3,
            sticky="nsew",
        )

root.mainloop()
