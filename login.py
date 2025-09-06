from tkinter import *
from PIL import ImageTk
class login:
    def __init__(self,root):
        self.root = root
        self.root.title("Login system")
        self.root.geometry("1199x600+100+50")
        self.root.resizable(False,False)

        #background image
        self.bg=ImageTk.PhotoImage(file="1.jpg")
        self.bg_image=Label(self.root,image=self.bg).place(x=0,y=0,relwidth=1,relheight=1)

        #login 
        Frame_login = Frame(self.root,bg="white")
        Frame_login.place(x=350,y=150,width=500,height=250)

        #title
        title = Label(Frame_login, text="Login Here",font=("Impact",25,"bold"),fg="#6162FF",bg="white").place(x=90,y=20)
        #subtitle = Label(Frame_login, text="Users Login Area",font=("Times New Roman",15,"bold"),fg="#292937",bg="white").place(x=90,y=50)


        #username
        user = Label(Frame_login, text="Username",font=("Times New Roman",15,"bold"),fg="grey",bg="white").place(x=90,y=60)
        self.Username = Entry(Frame_login, font=("Times New Roman",15),bg="#E7E6E6")
        self.Username.place(x=90,y=90)


        #Password
        password = Label(Frame_login, text="Password",font=("Times New Roman",15,"bold"),fg="grey",bg="white").place(x=90,y=120)
        self.Password = Entry(Frame_login, font=("Times New Roman",15),bg="#E7E6E6")
        self.Password.place(x=90,y=150)

        #button
        forget = Button(Frame_login, text="Forgot Password?",bd=0,font=("Times New Roman",12),fg="#6162FF",bg="white").place(x=90,y=180)
        submit = Button(Frame_login, text="Login",bd=0,font=("Times New Roman",15),bg="#6162FF",fg="white").place(x=90,y=210)

root =Tk()
obj=login(root)
root.mainloop()