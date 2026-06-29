
from tkinter import *
from tkinter import messagebox


top = Tk()
top.geometry("300x200")



def run():
    # messagebox.showinfo("Hello", "Red Button clicked")
    messagebox.showwarning("Not Allow","You are not allow here")
    messagebox.showerror("Error", "ERROR This def not running")

b1 = Button(top,text="TOP",background="red",activebackground="pink")
b2 =Button(top,text="RIGHT", command=run)
b3=Button(top,text="BOTTOM")
b4=Button(top,text="LEFT")
b1.pack(side=TOP)
b2.pack(side=RIGHT)
b3.pack(side=BOTTOM)
b4.pack(side=LEFT)
top.mainloop()
