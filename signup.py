
from tkinter import *
from PIL import Image, ImageTk
import subprocess
import database
import tkinter.messagebox as msg
from tkinter import ttk
def signin():
    root.destroy()
    subprocess.Popen(["python", "signin.py"])

def signup():
    name = ent1.get()
    email=ent2.get()
    password = ent3.get()
    aboutMyself = txt.get("1.0", "end-1c")
    role=roletb.get()

    if name=="" and email=="" and password=="" and aboutMyself=="" and role=="":
        msg.showinfo("Prompt","Empty record is not allowed, fill the form")
    
    else:
      database.con  
      database.cur.execute(''' insert into users(name,email,password,aboutMyself,role)
      values(?,?,?,?,?)''',(name,email,password,aboutMyself,role))
      database.con.commit()  
      msg.showinfo("Success","Record sent Successfully")

      ent1.delete(0, "end")
      ent2.delete(0, "end")
      ent3.delete(0, "end")
      txt.delete("1.0", "end")
      roletb.delete(0,"end")

root=Tk()
root.geometry('500x500+450+0')
root.title("Signup Page")
root.configure(bg='#3355ff')
root.resizable(0,0)


# Load the image
i = Image.open("images/cover.jpg")
photo = ImageTk.PhotoImage(i)

# Create a label to display the image
label =Label(root, image=photo, height=20)
label.pack(fill="both", expand=True)

victor=Label(root,text='Sign Up Here', font=("calibri",25,"bold"), bg='#3355ff',underline=5, fg="#fff")
victor.pack(side="top", pady=20)

victor=Label(root,text='Name:', font=("calibri",12,"bold"), bg='#3355ff', fg="#fff")
victor.pack(side="top")
ent1=Entry(width=40, relief="flat")
ent1.pack(side="top")

vict=Label(root,text='Email:', font=("calibri",12,"bold"), bg='#3355ff', fg="#fff")
vict.pack(side="top")
ent2=Entry(width=40, relief="flat")
ent2.pack(side="top")

vict1=Label(root,text='Password:', font=("calibri",12,"bold"), bg='#3355ff', fg="#fff")
vict1.pack(side="top")

ent3=Entry(width=40, relief="flat", show="*")
ent3.pack(side="top")

victd=Label(root,text='Abount Myself:', font=("calibri",12,"bold"), bg='#3355ff', fg="#fff")
victd.pack(side="top")

txt=Text(width=30, relief="flat", height=5)
txt.pack(side="top")
# new code for dropdown
lblrole=Label(root,text="Role", font=("calibri",12,"bold"), bg='#3355ff', fg="#fff")
lblrole.pack(side="top")
user=["admin","receptionist"]
roletb=ttk.Combobox(root, width=40,values=user)
roletb.pack( pady=10)


btn=Button(root, text="Register", bg="black",fg="white", relief="flat", width=20, command=signup)
btn.pack(pady=5)

show=Frame(root, width=20,height=20)
btn1=Button(show, text="Already have an account Sign in", bg="#3355ff",fg="white", relief="flat", width=20, 
command=signin)
btn1.grid(row=0,column=0)
show.pack()

root.mainloop()