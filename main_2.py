from tkinter import *
from tkinter import ttk

class MainApp :
    def __init__(self,root):
        self.root = root
        self.root.title("Aplikasi")
        self.root.geometry ("500x100")
        ttk.Label(self.root,text="Username :").pack()
        self.entry_username = ttk.Entry(self.root)
        self.entry_username.pack()

        ttk.Label(self.root,text="Paswoord :").pack()
        self.entry_password = ttk.Entry(self.root,show="*")
        self.entry_password.pack()

        ttk.Button(self.root, text="login",command=self.proses_login).pack()
        
    def proses_login (self) :
        username = self.entry_username.get()
        password = self.entry_password.get()    
        print(f"username is : {username},password is : {password}")


root = Tk()
app = MainApp(root)
root.mainloop()