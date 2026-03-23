from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector



class Help:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1350x750")
        self.root.title("Face Recognition System")


          # Title
        title_lbl = Label(self.root, text="HELP DESK", font=("times new roman", 30, "bold"), bg="white", fg="darkblue")
        title_lbl.place(x=0, y=0, width=1300, height=45)

        main_frame = Frame(self.root, bd=2)
        main_frame.place(x=30, y=50, width=1220, height=470)

        img3 = Image.open(r"C:\Users\A\OneDrive\Desktop\Project 1\Face recognition\help big.jpg").resize((1300, 610))
        self.photoimg3 = ImageTk.PhotoImage(img3)
        bg_img = Label(self.root, image=self.photoimg3)
        bg_img.place(x=0, y=50, width=1300, height=610)

        dep_label=Label(bg_img,text="Email: arvindkumar979814@gmail.com",font=("times new roman", 13, "bold"),bg="pink")
        dep_label.place(x=500,y=250)









if __name__ == "__main__":
    root = Tk()
    obj = Help(root)
    root.mainloop()        