from tkinter import*
parent=Tk()
parent.geometry("300x200")
name=Label(parent,text="Name").grid(row=0,column=0)
e1=Entry(parent).grid(row=0,column=1)
password=Label(parent,text="Password").grid(row=1,column=0)
e2=Entry(parent).grid(row=1,column=1)
Submit=Button(parent,text="Submit",padx=40).grid(row=2,column=1)
parent.mainloop()
