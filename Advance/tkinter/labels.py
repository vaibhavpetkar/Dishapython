'''
from tkinter import*
top=Tk()
top.geometry("500x500")
uname=Label(top,text="Username").place(x=30,y=50)
password=Label(top,text="Password").place(x=30,y=90)
sbmitbtn=Button(top,text="Submit",activebackground="pink",activeforeground="blue").place(x=30,y=120)
e1=Entry(top,width=50).place(x=100,y=50)
e2=Entry(top,width=20).place(x=100,y=90)
top.mainloop()


from tkinter import*
top=Tk()
top.geometry("500x500")
top.geometry("500x500")
#top config(bg="lightblue")            //to set background color
top["bg"]="#AACDDC"
top["bd"]="5"
top["relief"]="groove"
uname=Label(top,text="Username").place(x=30,y=50)
password=Label(top,text="Password").place(x=30,y=90)
sbmitbtn=Button(top,text="Submit",activebackground="pink",activeforeground="blue").place(x=100,y=120)
e1=Entry(top,width=50).place(x=100,y=50)
e2=Entry(top,width=20).place(x=100,y=90)
top.mainloop()
'''