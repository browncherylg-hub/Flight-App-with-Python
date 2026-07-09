from tkinter import *
from PIL import Image, ImageTk
import tkinter.messagebox as msg
import subprocess
import sqlite3 as sql
from tkinter import ttk
def rt():
    subprocess.Popen(["python","user.py"])
def dash():
    subprocess.Popen(["python","dashboard.py"])
def signin():
    email=ent1.get()
    password=ent2.get()
    role=roletb.get()
    if (email=="" or password=="" or role==""):
        msg.showinfo("Alert","empty record is not allowed, kindly fill the form")
        return
    con=sql.connect("inventory.db")
    cur=con.cursor()
    cur.execute(''' select * from users where email=? and password=? and role=? ''',(email,password,role))
    chuks=cur.fetchone()
    if chuks:
        msg.showinfo("Alert","Login Successful")
        root.destroy()
        if role.lower()=="admin":
            dash()
        elif role.lower()=="receptionist":
            rt()
        else:
            msg.showinfo("Alert","UnAuthorized")
    else:
        msg.showinfo("Alert","UnAuthorized User")

    con.close()

def dashboard():
    root.destroy()
    subprocess.Popen(["python", "dashboard.py"])

root=Tk()
root.geometry('500x400+450+0')
root.title("Signin Page")
root.configure(bg='#3355ff')
root.resizable(0,0)
cover=Frame(root,bg='#3355ff')

user=["admin","receptionist"]
tooni=Label(cover,text='Sign in here', font=("calibri",25,"bold"), bg='#3355ff',underline=5, fg="#fff")
tooni.grid(row=0, column=2)

# Load the image
i = Image.open("images/cover.jpg")
i = i.resize((50, 50))   # width, height
photo = ImageTk.PhotoImage(i) 

# Create a label to display the image
label =Label(cover, image=photo)
label.grid(row=0,column=3)

tooni=Label(cover,text='UserName:', font=("calibri",12,"bold"), bg='#3355ff', fg="#fff")
tooni.grid(row=1,column=1,padx=20)
ent1=Entry(cover,width=40, relief="flat")
ent1.grid(row=1,column=2, pady=20)

tooni=Label(cover,text='Password:', 
font=("calibri",12,"bold"), 
bg='#3355ff', fg="#fff")
tooni.grid(row=2,column=1,padx=20)

ent2=Entry(cover, width=40, 
relief="flat", show="*")
ent2.grid(row=2,column=2)

lblrole=Label(cover,text="Role", font=("calibri",12,"bold"), bg='#3355ff', fg="#fff")
lblrole.grid(row=3 ,column=1)
roletb=ttk.Combobox(cover, width=35,values=user)
roletb.grid(row=3 ,column=2)

btn=Button(cover, text="Login", 
bg="black",fg="white", relief="flat", 
width=20, command=signin)
btn.grid(row=4,column=2, pady=20)

def hello():
    msg.showinfo("Alert","Hi Mercy Tooni")

def Quit():
    root.destroy()

menubar = Menu(root)  
menubar.add_command(label="File", command=hello)  
menubar.add_command(label="Quit!", command=Quit)  

# display the menu  
root.config(menu=menubar)  

cover.grid(row=0,column=0)
root.mainloop()