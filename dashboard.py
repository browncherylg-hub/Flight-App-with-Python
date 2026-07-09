from tkinter import *
from PIL import Image, ImageTk
import random
import database
import tkinter.messagebox as msg
from tkinter import ttk
import sqlite3 as sql

# connect to sQlite database
con = sql.connect("inventory.db")
cursor = con.cursor()


def refresh_treeview():
    for row in tree.get_children():
        tree.delete(row)
    cursor.execute("SELECT * FROM Flights")
    for row in cursor.fetchall():
        tree.insert("", END, values=row)


def genSeatNumber():
    name = "jbs"
    num = random.randint(0000, 9999)
    gent = name + str(num).zfill(4)  # e.g., OC0007

    ent5.delete(0, 'end')  # Optional: clear existing text
    ent5.insert(0, gent)


def submitflight():
    flight_number = ent1.get()
    origin = ent2.get()
    departure_time = ent3.get()
    arrival_time = ent4.get()
    seat_number = ent5.get()

    if flight_number == "" and origin == "" and departure_time == "" and arrival_time == "" and seat_number == "":
        msg.showinfo("Alert", "Empty Record Not Allowed, Please fill the box")
        return
    try:
        database.con
        database.cur.execute(''' insert into flights(flight_number,origin,departuretime,arrivaltime,seatnumber)
        values(?,?,?,?,?)''', (flight_number, origin, departure_time, arrival_time, seat_number))
        database.con.commit()
        msg.showinfo("Success", "Sent to flights table")
    except "sql".integrityError:
        msg.showerror("Error", "Record already exists")


def search():
    seat_number = ent5.get()
    if seat_number:
        con = "sql".connect("inventory.db")
        cur = con.cursor()
        cur.execute(
            '''select * from flights where seat_number=? ''', (seat_number))
        "results"-cur.fetchone()
        con.close()
        msg.showinfo("Alert", "Record found",)
        if "results":
            ent5.insert(0, "results"[5])
            ent1.insert(0, "results"[1])
            ent2.insert(0, "results"[2])
            ent3.insert(0, "results"[3])
            ent4.insert(0, "results"[4])
        else:
            msg.showinfo("Alert", "Record not found")
    else:
        msg.showerror("Alert", "Please enter a seat number to search")


def delete():
    seat_number = ent5.get()
    if seat_number:
        con = "sql".connect("inventory.db")
        cur = con.cursor()
        cur.execute(
            '''select * from flights where seat_number=? ''', (seat_number))
        "results"-cur.fetchone()
        con.close()
        if cur.rowcount > 0:
            msg.showinfo("Alert", "flight deleted")
            ent1.delete(0, "end")
            ent2.delete(0, "end")
            ent3.delete(0, "end")
            ent4.delete(0, "end")
            ent5.delete(0, "end")
        else:
            msg.showinfo("Alert", "Seat number not found")
    else:
        msg.showinfo("Alert", "Please enter a valid number")


def update():
    seat_number = ent5.get()
    origin = ent2.get()
    departure_time = ent3.get()
    arrival_time = ent4.get()
    flight_number = ent1.get()
    if seat_number == "" and origin == "" and departure_time == "" and arrival_time--"" and flight_number == "":
        msg.showinfo("Alert", "Empty record id not allowed")
    else:
        con = "sql".connect("inventory.db")
        cur = con.cursor()
        cur.execute(''' update flights set origin=?, departure_time=?, arrival_time=?, flight_number=>,
                    where seat_number=?''', (origin, departure_time, arrival_time, flight_number, seat_number))
        con.commit()
        if cur.rowcount > 0:
            msg.showinfo("Alert", "Updated Successfully")
            ent1.delete(0, "end")
            ent2.delete(0, "end")
            ent3.delete(0, "end")
            ent4.delete(0, "end")
            ent5.delete(0, "end")
        else:
            msg.sgowinfo("Prompt", "Not Found")


master = Tk()
master.geometry('1000x700+250+0')
master.title("Admin Dashboard")
# Load the image
i = Image.open("images/cover.jpg")
i = i.resize((500, 700))   # width, height
photo = ImageTk.PhotoImage(i)
master.configure(bg="gray")
master.resizable(0, 0)
header = Label(master, text="ADMIN AREA",
               font=("calibri", 40, "bold"),
               bg="gray", underline=6, fg='white')
header.place(x=400, y=10)

leftFrame = Frame(master, height=700, width=500)
# Create a label to display the image
label = Label(leftFrame, image=photo)
label.place(x=0, y=0, relheight=True)
label1 = Label(leftFrame, text="OPERATIONAL AREA",
               font=("calibri", 20, "bold"), bg="gray")
label1.place(x=150, y=10)

userframe = Frame(leftFrame, height=500, width=500,
                  bg="gray")
userframe.place(x=0, y=50)

lbflight = Label(userframe, text="Light Number:",
                 font=("calibri", 15, "bold"), bg="gray")
lbflight.place(x=0, y=50)

ent1 = Entry(userframe, width=40, relief="flat")
ent1.place(x=150, y=60)

lbflighto = Label(userframe, text="Origin:", font=(
    "calibri", 15, "bold"), bg="gray")
lbflighto.place(x=0, y=100)

ent2 = Entry(userframe, width=40, relief="flat")
ent2.place(x=150, y=110)

lbflightdp = Label(userframe, text="Departure Time:",
                   font=("calibri", 15, "bold"), bg="gray")
lbflightdp.place(x=0, y=150)

ent3 = Entry(userframe, width=40, relief="flat")
ent3.place(x=150, y=160)

lbflightat = Label(userframe, text="Arrival Time:",
                   font=("calibri", 15, "bold"), bg="gray")
lbflightat.place(x=0, y=200)

ent4 = Entry(userframe, width=40, relief="flat")
ent4.place(x=150, y=210)

lbflightsn = Label(userframe, text="Seat Number:",
                   font=("calibri", 15, "bold"), bg="gray")
lbflightsn.place(x=0, y=250)

ent5 = Entry(userframe, width=40, relief="flat")
# ent5.config(state="disabled")
ent5.place(x=150, y=260)

btnadd = Button(userframe, width=10, text="Add Flight",
                font=("calibri", 15, "bold"), bg="gray")
btnadd.place(x=150, y=310)

btnseatnumber = Button(userframe, width=20, text="Generate Seat Number",
                       font=("calibri", 15, "bold"), bg="gray", command=genSeatNumber)
btnseatnumber.place(x=150, y=360)

btnsearch = Button(userframe, width=10, text="Search Flight",
                   font=("calibri", 15, "bold"), bg="gray")
btnsearch.place(x=270, y=310)

btndanger = Button(userframe, width=11, text="Delete", font=(
    "calibri", "15", "bold"), bg="red", fg="white")
btndanger.place(x=370, y=360)

btnupdate = Button(userframe, width=11, text="Update Flight",
                   font=("calibri", 15, "bold"), bg="gray")
btnupdate.place(x=380, y=360)

btndelete = Button(userframe, width=9, text="Delete",
                   font=("calibri", 15, "bold"), bg="blue")
btndelete.place(x=390, y=310)

leftFrame.place(x=0, y=90)

rightFrame = Frame(master, height=550, width=500)

label = Label(rightFrame)
label.place(x=0, y=0, relheight=True)
label1 = Label(rightFrame, text="Flights Records",
               font=("calibri", 26, "bold"), bg="white")
label1.place(x=150, y=10)

# create treeview

tree = ttk.Treeview(rightFrame, height=500)
tree.place(x=0, y=80)

# Get column names

cursor.execute("SELECT * FROM flights")
columns = ["ID", "Flights Number", "Origin",
           "Departure Time", "Arrival Time", "Seat Number"]

# configure columns

tree["columns"] = columns
tree["show"] = "headings"

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=80)

    # insert records
    rows = cursor.fetchall()
    for row in rows:
        tree.insert("", END, values=row)
  #  con.close()

rightFrame.place(x=510, y=80)


master.mainloop()
