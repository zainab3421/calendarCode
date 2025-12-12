#lock in!lock in!lock in!lock in!lock in!lock in!lock in!lock in!lock in!
from tkinter import *
import calendar

gui = Tk()
gui.geometry("550x600")
gui.config(background="CadetBlue2")
#i like cats
def displayCalendar():
    newGui = Tk()
    newGui.geometry("550x600")
    newGui.config(background="white")
    content = calendar.calendar(int(inputYear.get()))
    label1 = Label(newGui,text = content,font="Consolas 10 bold")
    label1.grid(row=5,column=1,padx=20)
    newGui.mainloop()



title = Label(text="Calender",font=('calibri',40,'bold'),background="CadetBlue2")
title.pack()

inputYear = Entry()
inputYear.pack()
showCalendar = Button(text="Show Calendar",command=displayCalendar)
showCalendar.pack()

gui.mainloop()