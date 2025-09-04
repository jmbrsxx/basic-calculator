import tkinter as tk

root = tk.Tk()
root.title("Calculator")
root.geometry("400x300")

def press(key):
    entry_var.set(entry_var.get() + str(key))

def calculate():
    try:
        result = eval(entry_var.get())
        entry_var.set(result)
    except:
        entry_var.set("error")

def clear():
    entry_var.set("")

buttons = [("1", 1, 0), ("2", 1 , 1), ("3",1, 2),
           ("4", 2, 0), ("5", 2, 1), ("6", 2, 2),
           ("7", 3, 0), ("8", 3, 1), ("9", 3, 2),
           ("+", 4, 0), ("-", 4, 1), ("/" , 4, 2),
           ("*", 5, 0), ("c", 5, 1), ("=", 5, 2)
]

for (text, row, col) in buttons:
    if text == "c":
        b = tk.Button(text=text, command=clear)
        b.grid(row=row, column=col, padx=5, pady=5)
    elif text == "=":
        b = tk.Button(text=text, command=calculate)
        b.grid(row=row, column=col, padx=5, pady=5)
    else:
        b = tk.Button(text=text, command= lambda t=text: press(t))
        b.grid(row=row, column=col, padx=5, pady=5)

entry_var = tk.StringVar()
entry = tk.Entry(root, textvariable=entry_var, width=20, font=("arial", 18))
entry.grid(row=0, column=0, columnspan=3)

root.mainloop()