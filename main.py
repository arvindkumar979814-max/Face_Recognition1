from tkinter import *
from tkinter import ttk
import tkinter.messagebox
from PIL import Image, ImageTk
from student import Student
import os
from time import strftime
from datetime import datetime
import tkinter
from attendance import Attendance
from developer import Developer
from help import Help
from tkinter import messagebox
from train import Train
from face_recognition import Face

class Face_Recognition_System:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1000x600")  # Set a valid size
        self.root.title("Face Recognition System")

        # First image
        img = Image.open(r"C:\Users\A\OneDrive\Desktop\Project 1\Face recognition\ICFAI.jpg")
        img = img.resize((450, 130))
        self.photoimg = ImageTk.PhotoImage(img)

        f_lbl = Label(self.root, image=self.photoimg)
        f_lbl.place(x=0, y=0, width=450, height=130)

        # Second image
        img1 = Image.open(r"C:\Users\A\OneDrive\Desktop\Project 1\Face recognition\HA.jpg")
        img1 = img1.resize((450, 130))
        self.photoimg1 = ImageTk.PhotoImage(img1)

        f_lbl1 = Label(self.root, image=self.photoimg1)  
        f_lbl1.place(x=450, y=0, width=450, height=130)



          # third image
        img2 = Image.open(r"C:\Users\A\OneDrive\Desktop\Project 1\Face recognition\gr.jpg")
        img2 = img2.resize((450, 130))
        self.photoimg2 = ImageTk.PhotoImage(img2)

        f_lbl2 = Label(self.root, image=self.photoimg2)  
        f_lbl2.place(x=900, y=0, width=450, height=130)


        # biground image
        img3 = Image.open(r"C:\Users\A\OneDrive\Desktop\Project 1\Face recognition\bioground.jpg")
        img3 = img3.resize((1300, 610))
        self.photoimg3 = ImageTk.PhotoImage(img3)

        bg_img = Label(self.root, image=self.photoimg3)  
        bg_img.place(x=0, y=130, width=1300, height=610)

        #font hading
        title_lbl=Label(bg_img,text="FACE RECOGNITION ATTENDANCE SYSTEM SOFTWARE IN ICFAI UNIVERSITY", font=("times new roman",22,"bold"),bg="white",fg="red")
        title_lbl.place(x=0,y=0,width=1300,height=45)

        #=====time======
        def time():
            string = strftime('%H:%M:%S %p')
            lbl.config(text = string)
            lbl.after(1000,time)

        lbl = Label(title_lbl, font = ('times new roman',14, 'bold'),background='white',foreground='blue')
        lbl.place(x=0,y=(0),width=100,height=50)
        time()

        #student  image
        img4 = Image.open(r"C:\Users\A\OneDrive\Desktop\Project 1\Face recognition\student de.jpg")
        img4 = img4.resize((150,150))
        self.photoimg4 = ImageTk.PhotoImage(img4)


         #face detector
        img5 = Image.open(r"C:\Users\A\OneDrive\Desktop\Project 1\Face recognition\face detector.jpg")
        img5 = img5.resize((150,150))
        self.photoimg5 = ImageTk.PhotoImage(img5)

        b1=Button(bg_img,image=self.photoimg5,command=self.face_data,cursor="hand2")
        b1.place(x=420,y=100, width=150,height=150)

        b1_1=Button(bg_img,text="Face Detector",cursor="hand2",command=self.face_data,font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        b1_1.place(x=420,y=230, width=150,height=30)

        # Attendance
        img6 = Image.open(r"C:\Users\A\OneDrive\Desktop\Project 1\Face recognition\atta.png")
        img6 = img6.resize((150,150))
        self.photoimg6 = ImageTk.PhotoImage(img6)

        b1=Button(bg_img,image=self.photoimg6,command=self.attendance_data,cursor="hand2")
        b1.place(x=680,y=100, width=150,height=150)

        b1_1=Button(bg_img,text="Attendance",cursor="hand2",command=self.attendance_data,font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        b1_1.place(x=680,y=230, width=150,height=30)



        # Help Desk
        img7 = Image.open(r"C:\Users\A\OneDrive\Desktop\Project 1\Face recognition\HELP.jpg")
        img7 = img7.resize((150,150))
        self.photoimg7 = ImageTk.PhotoImage(img7)

        b1=Button(bg_img,image=self.photoimg7,command=self.help_data,cursor="hand2")
        b1.place(x=950,y=100, width=150,height=150)

        b1_1=Button(bg_img,text="Help Desk",command=self.help_data,cursor="hand2",font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        b1_1.place(x=950,y=230, width=150,height=30)


         # train data
        img8 = Image.open(r"C:\Users\A\OneDrive\Desktop\Project 1\Face recognition\Train data.jpg")
        img8 = img8.resize((150,150))
        self.photoimg8 = ImageTk.PhotoImage(img8)

        b1=Button(bg_img,image=self.photoimg8,command=self.train_data,cursor="hand2")
        b1.place(x=150,y=330, width=150,height=150)

        b1_1=Button(bg_img,text="Train Data",cursor="hand2",command=self.train_data,font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        b1_1.place(x=150,y=470, width=150,height=30)


         # Photo
        img9 = Image.open(r"C:\Users\A\OneDrive\Desktop\Project 1\Face recognition\photo.jpg")
        img9 = img9.resize((150,150))
        self.photoimg9 = ImageTk.PhotoImage(img9)

        b1=Button(bg_img,image=self.photoimg9,command=self.open_img,cursor="hand2")
        b1.place(x=420,y=330, width=150,height=150)

        b1_1=Button(bg_img,text="Photos",command=self.open_img,cursor="hand2",font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        b1_1.place(x=420,y=470, width=150,height=30)



        # Developer
        img10 = Image.open(r"C:\Users\A\OneDrive\Desktop\Project 1\Face recognition\Developer.jpg")
        img10 = img10.resize((150,150))
        self.photoimg10 = ImageTk.PhotoImage(img10)

        b1=Button(bg_img,image=self.photoimg10,command=self.developer_data,cursor="hand2")
        b1.place(x=680,y=330, width=150,height=150)

        b1_1=Button(bg_img,text="Developer",cursor="hand2",command=self.developer_data,font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        b1_1.place(x=680,y=470, width=150,height=30)



        # Exit
        img11 = Image.open(r"C:\Users\A\OneDrive\Desktop\Project 1\Face recognition\EXIT.png")
        img11 = img11.resize((150,150))
        self.photoimg11 = ImageTk.PhotoImage(img11)

        b1=Button(bg_img,image=self.photoimg11,command=self.iExit,cursor="hand2")
        b1.place(x=950,y=330, width=150,height=150)

        b1_1=Button(bg_img,text="Exit",cursor="hand2",command=self.iExit,font=("times new roman",15,"bold"),bg="darkblue",fg="white")
        b1_1.place(x=950,y=470, width=150,height=30)

    
        #=======Function Buttons=========
       

        # Example for Student button:
        b1 = Button(bg_img, image=self.photoimg4, cursor="hand2", command=self.Student_Details)
        b1.place(x=150, y=100, width=150, height=150)

        b1_1 = Button(bg_img, text="Student Details", font=("times new roman", 15, "bold"),
                      bg="darkblue", fg="white", command=self.Student_Details)
        b1_1.place(x=150, y=230, width=150, height=30)

        # ... the rest of your code ...
    def open_img(self):
        os.startfile("data")

    def Student_Details(self):
        self.new_window = Toplevel(self.root)
        self.app = Student(self.new_window)

    def attendance_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Attendance(self.new_window)



    def developer_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Developer(self.new_window)


    def train_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Train(self.new_window)



    def help_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Help(self.new_window)

    def face_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Face(self.new_window)



    def iExit(self):
        self.iExit=tkinter.messagebox.askyesno("Face Recognition","Are you sure exit this project",parent=self.root)
        if self.iExit >0:
            self.root.destroy()
        else:
            return





       
        















if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition_System(root)
    root.mainloop()
