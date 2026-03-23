from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector



class Developer:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1350x750")
        self.root.title("Face Recognition System")
        
          # Title
        title_lbl = Label(self.root, text="DEVELOPER", font=("times new roman", 30, "bold"), bg="white", fg="darkblue")
        title_lbl.place(x=0, y=0, width=1300, height=45)

        main_frame = Frame(self.root, bd=2)
        main_frame.place(x=30, y=50, width=1220, height=470)

        img3 = Image.open(r"C:\Users\A\OneDrive\Desktop\Project 1\Face recognition\Developer.jpg").resize((1300, 610))
        self.photoimg3 = ImageTk.PhotoImage(img3)
        bg_img = Label(self.root, image=self.photoimg3)
        bg_img.place(x=0, y=50, width=1300, height=610)

        # Dev label frame
        Dev_frame = LabelFrame(bg_img, bd=2, relief=RIDGE,bg=("white"), text="Developer Details", font=("times new roman", 12, "bold"))
        Dev_frame.place(x=850, y=10, width=400, height=550)


        img = Image.open(r"C:\Users\A\OneDrive\Desktop\Project 1\Face recognition\Arvind.jpg").resize((120, 120))
        self.photoimg = ImageTk.PhotoImage(img)
        bg_img = Label(Dev_frame, image=self.photoimg)
        bg_img.place(x=250, y=0, width=120, height=120)


        im1 = Image.open(r"C:\Users\A\OneDrive\Desktop\Project 1\Face recognition\vik.jpg").resize((120, 120))
        self.photoim1 = ImageTk.PhotoImage(im1)
        bg_im1 = Label(Dev_frame, image=self.photoim1)
        bg_im1.place(x=250, y=130, width=120, height=120)

        img1 = Image.open(r"C:\Users\A\OneDrive\Desktop\Project 1\Face recognition\niraj.jpg").resize((120, 120))
        self.photoimg1 = ImageTk.PhotoImage(img1)
        bg_img1 = Label(Dev_frame, image=self.photoimg1)
        bg_img1.place(x=250, y=260, width=120, height=120)

        img2 = Image.open(r"C:\Users\A\OneDrive\Desktop\Project 1\Face recognition\rah.jpg").resize((120, 120))
        self.photoimg2 = ImageTk.PhotoImage(img2)
        bg_img2 = Label(Dev_frame, image=self.photoimg2)
        bg_img2.place(x=250, y=390, width=120, height=120)

        # arvind
        dep_label=Label(Dev_frame,text="Hello My Name Arvind Kumar",font=("times new roman", 13, "bold"),bg="white")
        dep_label.place(x=0,y=5)

        dep_label=Label(Dev_frame,text="I am Bca(ds&ai) Student",font=("times new roman", 13, "bold"),bg="white")
        dep_label.place(x=0,y=30)
        # Vikash
        dep_label=Label(Dev_frame,text="Hello My Name Vikash sharma",font=("times new roman", 13, "bold"),bg="white")
        dep_label.place(x=0,y=140)

        dep_label=Label(Dev_frame,text="I am Bca(ds&ai) Student",font=("times new roman", 13, "bold"),bg="white")
        dep_label.place(x=0,y=170)

        # niraj
        dep_label=Label(Dev_frame,text="Hello My Name Niraj Varma",font=("times new roman", 13, "bold"),bg="white")
        dep_label.place(x=0,y=270)
        dep_label=Label(Dev_frame,text="I am Bca(ds&ai) Student",font=("times new roman", 13, "bold"),bg="white")
        dep_label.place(x=0,y=300)

        # rahul
        dep_label=Label(Dev_frame,text="Hello My Name Rahul Kumar Yadav",font=("times new roman", 11, "bold"),bg="white")
        dep_label.place(x=0,y=400)
        dep_label=Label(Dev_frame,text="I am Bca(ds&ai) Student",font=("times new roman", 13, "bold"),bg="white")
        dep_label.place(x=0,y=430)







        





if __name__ == "__main__":
    root = Tk()
    obj = Developer(root)
    root.mainloop()        