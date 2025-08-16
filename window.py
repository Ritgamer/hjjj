from tkinter import *
from datetime import date
window = Tk()
window.title("My first Thinker Window")
window.geometry("500x400")
window.configure(bg="light blue")

window.mainloop()
l1= Label(text="Hello Everyone", bg="dark blue",fg="white",width="300",height="1")
l2= Label(text="Enter your Name", bg="cyan",fg="black",width="100",height="2")
e1=Entry()
def display():
    name =e1.get()
    message = "hello "+name+"\nToday is : "
    textbox.insert(END, message)
    textbox.insert(END,date.today())
b1 =Button(text="Sumbit",bg="pink",fg="white",command=display)
textbox=Text(width="300",height=3,bg="White",fg="black")

l1.pack()
l2.pack()
e1.pack()
b1.pack()
textbox.pack()
window.mainloop()