from tkinter import *

top = Tk()

top.geometry("200x200")

# creating a simple canvas
c = Canvas(top, bg="pink", height="200", width=200)

arc = c.create_arc((1, 30, 100, 200), start=1, extent=250, fill="white")

c.pack()

top.mainloop()
