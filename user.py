# method 3
from tkinter import *

master = Tk()
master.geometry('1000x700+250+0')
master.title("Admin Dashboard")
master.configure(bg='#666')
master.resizable(1, 1)

header = Label(master, text="Passenger Flight Manifest Slip",
               font=("calibri", 40, "bold"),
               bg='#666', underline=6, fg='white')
header.place(x=200, y=10)

Frame = Frame(master, width=800, height=500)
lbl = Label(Frame, text="Flight Ticket", font=(
    "calibri", 20, "bold"), fg="#666", underline=6,)
lbl.place(x=100, y=0)

fn = Label(Frame, text="Flight Number", font=(
    "calibri", 14, "bold"), fg="#666", underline=6)
lbl.place(x=100, y=50)

fne = Entry(Frame, width=60, relief="flat")
fne.place(x=250, y=60)

o = Label(Frame, text="Flight Origin", font=(
    "calibri", 14, "bold"), fg="#666", underline=6)
o.place(x=100, y=90)

oe = Entry(Frame, width=60, relief="flat")
oe.place(x=250, y=90)

at = Label(Frame, text="Arrival Time", font=(
    "calibroi", 14, "bold"), fg="#666", underline=6)
at.place(x=100, y=130)

ate = Entry(Frame, width=60, relief="flat")
ate.place(x=250, y=130)

dt = Label(Frame, text="Departure Time", font=(
    "calibri", 14, "bold"), fg="#666", underline=6)
dt.place(x=100, y=170)

dte = Entry(Frame, width=60, relief="flat")
dte.place(x=250, y=170)

sn = Label(Frame, text="Seat Number", font=(
    "calibri", 14, "bold"), fg="#666", underline=6)
sn.place(x=100, y=21)

sne = Entry(Frame, width=60, relief="flat")
sne.place(x=250, y=210)

uid = Label(Frame, text="User Id", font=(
    "calibri", 14, "bold"), fg="#666", underline=6)
uid.place(x=100, y=250)

uide = Entry(Frame, width=60, relief="flat")
uide.place(x=250, y=250)

Btnprint = Button(Frame, text="Print Manifest", fg="white", bg="#666")
Btnprint.place(x=250, y=290)

Frame.place(x=100, y=90)
master.mainloop()
