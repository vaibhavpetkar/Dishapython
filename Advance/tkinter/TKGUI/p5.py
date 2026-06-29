
from tkinter import *

top = Tk()

top.geometry("400x200")


l1 = Label(top,text="Name:").place(x = 30,y = 50)
e1 =Entry(top).place(x = 100, y = 50)

sbmitbtn = Button(top,cursor="watch", text = "Submit",activebackground = "pink", activeforeground = "blue").place(x = 30, y = 170)


top.mainloop()

