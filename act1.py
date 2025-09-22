from tkinter import *
from tkinter import messagebox

root = Tk()
root.geometry("400x400")

def msg():
    messagebox.showinfo("virus scan","no virus found")

button = Button(root , text="scan for a viruus",command=msg)
button.place(x=150,y=180)

root.mainloop()
