from tKinter import *

master = Tk()
master.geometry("1000x700+250+0")
master.configure(bg="#666666")
master.title("USER DASHBOARD")
master.resizable(1, 1)

header = Label(master, text="FRONT DESK", font+("calibri", 30, "bold"), bg+"#666666", fg="#fff")
header.place(x=400, y=60)

master.mainloop()
