'''
from tkinter import*
parent=Tk()
parent.geometry("500x500")
redbutton=Button(parent,text="Red",fg="red")
blackbutton=Button(parent,text="Black",fg="black")
bluebutton=Button(parent,text="Blue",fg="blue")
greenbutton=Button(parent,text="Green",fg="green")
redbutton.pack(side=LEFT)
blackbutton.pack(side=RIGHT)
bluebutton.pack(side=TOP)
greenbutton.pack(side=BOTTOM)
parent.mainloop()
'''