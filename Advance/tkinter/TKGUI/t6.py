import tkinter as tk
from functools import partial

root = tk.Tk()

def add(r,n1,n2):
    a =(n1.get())
    b= (n2.get())
    c = int(a)+int(b)

    r.config(text="Result %d"%(c))
    return




number1 = tk.StringVar()
number2 = tk.StringVar()

root.geometry('400x200')
root.title('Calculator')

labelNum1 = tk.Label(root, text="A").grid(row=1, column=0)
labelNum2 = tk.Label(root, text="B").grid(row=2, column=0)

labelResult = tk.Label(root)
labelResult.grid(row=7, column=2)

entryNum1 = tk.Entry(root, textvariable=number1).grid(row=1, column=2)

entryNum2 = tk.Entry(root, textvariable=number2).grid(row=2, column=2)

add = partial(add,labelResult, number1, number2)


addition = tk.Button(root, text="Addition", command=add).grid(row=3, column=0)



root.mainloop()