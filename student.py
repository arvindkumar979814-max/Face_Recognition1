from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import os
import cv2




class Student:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1350x750")
        self.root.title("Face Recognition System")


        #=======variables=======
        self.var_Dep=StringVar()
        self.var_course=StringVar()
        self.var_year=StringVar()
        self.var_semester=StringVar()
        self.var_std_id=StringVar()
        self.var_name=StringVar()
        self.var_roll=StringVar()
        self.var_gender=StringVar()
        self.var_Dob=StringVar()
        self.var_email=StringVar()
        self.var_phone=StringVar()
        self.var_subject=StringVar()
        
        



        # Top images
        img = Image.open(r"C:\Users\A\OneDrive\Desktop\Project 1\Face recognition\student 1.jpg").resize((450, 130))
        self.photoimg = ImageTk.PhotoImage(img)
        Label(self.root, image=self.photoimg).place(x=0, y=0, width=450, height=130)

        img1 = Image.open(r"C:\Users\A\OneDrive\Desktop\Project 1\Face recognition\student 2.jpg").resize((450, 130))
        self.photoimg1 = ImageTk.PhotoImage(img1)
        Label(self.root, image=self.photoimg1).place(x=450, y=0, width=450, height=130)

        img2 = Image.open(r"C:\Users\A\OneDrive\Desktop\Project 1\Face recognition\student 3.jpg").resize((450, 130))
        self.photoimg2 = ImageTk.PhotoImage(img2)
        Label(self.root, image=self.photoimg2).place(x=900, y=0, width=450, height=130)

        # Background
        img3 = Image.open(r"C:\Users\A\OneDrive\Desktop\Project 1\Face recognition\bioground.jpg").resize((1300, 610))
        self.photoimg3 = ImageTk.PhotoImage(img3)
        bg_img = Label(self.root, image=self.photoimg3)
        bg_img.place(x=0, y=130, width=1300, height=610)

        # Title
        title_lbl = Label(bg_img, text="STUDENT MANAGEMENT SYSTEM", font=("times new roman", 30, "bold"), bg="white", fg="darkgreen")
        title_lbl.place(x=0, y=0, width=1300, height=45)

        main_frame = Frame(bg_img, bd=2)
        main_frame.place(x=30, y=50, width=1220, height=470)
        
        # left label frame
        Left_frame = LabelFrame(main_frame, bd=2, relief=RIDGE,bg=("white"), text="Student Details", font=("times new roman", 12, "bold"))
        Left_frame.place(x=15, y=10, width=580, height=450)

        img_left = Image.open(r"C:\Users\A\OneDrive\Desktop\Project 1\Face recognition\student 1.jpg")
        img_left = img_left.resize((560, 100))
        self.photoimg_left = ImageTk.PhotoImage(img_left)

        bg_img = Label(Left_frame, image=self.photoimg_left)  
        bg_img.place(x=5, y=0, width=560, height=100)

        #current course
        Left_frame = LabelFrame(Left_frame, bd=2, relief=RIDGE,bg=("white"), text="Current Course information", font=("times new roman", 12, "bold"))
        Left_frame.place(x=5, y=100, width=560, height=95)

        # Department
        dep_label=Label(Left_frame,text="Department",font=("times new roman", 12, "bold"),bg="white")
        dep_label.grid(row=0,column=0,padx=10)

        dep_combo=ttk.Combobox(Left_frame,textvariable=self.var_Dep,font=("times new roman", 12, "bold"),state="readonly",width=14 )
        dep_combo["values"]=("Select Department","ICFAIManagement School","ICFAI Tech School","ICFAI LAW School")
        dep_combo.current(0)
        dep_combo.grid(row=0,column=1,padx=2,pady=5)


         # COURSE
        course_label=Label(Left_frame,text="Course",font=("times new roman", 12, "bold"),bg="white")
        course_label.grid(row=0,column=2,padx=10)

        course_combo=ttk.Combobox(Left_frame,textvariable=self.var_course,font=("times new roman", 12, "bold"),state="readonly",width=14 )
        course_combo["values"]=("Select Course","BCA","BCA(DS & AI)","BCA(CS)","MCA","MBA","BBA","BTech","BA-LLB","BBA","BBA-LLB")
        course_combo.current(0)
        course_combo.grid(row=0,column=3,padx=2,pady=5)




         # Year
        year_label=Label(Left_frame,text="Year",font=("times new roman", 12, "bold"),bg="white")
        year_label.grid(row=1,column=0,padx=10)

        year_combo=ttk.Combobox(Left_frame,textvariable=self.var_year,font=("times new roman", 12, "bold"),state="readonly",width=14 )
        year_combo["values"]=("Select Year","2020","2021","2022","2023","2024","2025","2026","2027")
        year_combo.current(0)
        year_combo.grid(row=1,column=1,padx=10,pady=5)




         # Semester
        semester_label=Label(Left_frame,text="Semester",font=("times new roman", 12, "bold"),bg="white")
        semester_label.grid(row=1,column=2,padx=10)

        semester_combo=ttk.Combobox(Left_frame,textvariable=self.var_semester,font=("times new roman", 12, "bold"),state="readonly",width=14 )
        semester_combo["values"]=("Select Semestre","Semester-1","Semester-2","Semester-3","Semester-4","Semester-5","Semester-6","Semester-7","Semester-8")
        semester_combo.current(0)
        semester_combo.grid(row=1,column=3,padx=2,pady=5)

        # class student information
        class_Student_frame = LabelFrame(main_frame, bd=2, relief=RIDGE,bg=("white"), text="Class Student Imformation", font=("times new roman", 12, "bold"))
        class_Student_frame.place(x=25, y=225, width=560, height=230)
        # studentId
        studentId_label=Label(class_Student_frame,text="StudentId:",font=("times new roman", 12, "bold"),bg="white")
        studentId_label.grid(row=0,column=0,padx=10,pady=2)

        studentId_entry=ttk.Entry(class_Student_frame,width=15,textvariable=self.var_std_id,font=("times new roman", 12, "bold"))
        studentId_entry.grid(row=0,column=1,padx=5,pady=2)


         # student name
        studentName_label=Label(class_Student_frame,text="Student Name:",font=("times new roman", 12, "bold"),bg="white")
        studentName_label.grid(row=0,column=2,padx=10,pady=2)

        studentName_entry=ttk.Entry(class_Student_frame,width=15,textvariable=self.var_name,font=("times new roman", 12, "bold"))
        studentName_entry.grid(row=0,column=3,padx=5,pady=2)



         # Roll No
        roll_no_label=Label(class_Student_frame,text="Roll No:",font=("times new roman", 12, "bold"),bg="white")
        roll_no_label.grid(row=1,column=2,padx=10,pady=2)

        roll_no_entry=ttk.Entry(class_Student_frame,width=15,textvariable=self.var_roll,font=("times new roman", 12, "bold"))
        roll_no_entry.grid(row=1,column=3,padx=5,pady=2)


         # Gender
        gender_label=Label(class_Student_frame,text="Gender:",font=("times new roman", 12, "bold"),bg="white")
        gender_label.grid(row=1,column=0,padx=10,pady=2)
                          
        gender_combo=ttk.Combobox(class_Student_frame,textvariable=self.var_gender,font=("times new roman", 12, "bold"),state="readonly",width=13 )
        gender_combo["values"]=("Select Gender","Male","Female","Other")
        gender_combo.current(0)
        gender_combo.grid(row=1,column=1,pady=5)


         # D O B
        dob_label=Label(class_Student_frame,text="DOB:",font=("times new roman", 12, "bold"),bg="white")
        dob_label.grid(row=2,column=0,padx=10,pady=2)

        dob_entry=ttk.Entry(class_Student_frame,width=15,textvariable=self.var_Dob,font=("times new roman", 12, "bold"))
        dob_entry.grid(row=2,column=1,padx=5,pady=2)

         # Email Id
        email_label=Label(class_Student_frame,text="Email:",font=("times new roman", 12, "bold"),bg="white")
        email_label.grid(row=2,column=2,padx=10,pady=2)

        email_entry=ttk.Entry(class_Student_frame,width=15,textvariable=self.var_email,font=("times new roman", 12, "bold"))
        email_entry.grid(row=2,column=3,padx=10,pady=2)

         #phone no
        phone_label=Label(class_Student_frame,text="Phone No:",font=("times new roman", 12, "bold"),bg="white")
        phone_label.grid(row=3,column=0,padx=10,pady=2)

        phone_entry=ttk.Entry(class_Student_frame,width=15,textvariable=self.var_phone,font=("times new roman", 12, "bold"))
        phone_entry.grid(row=3,column=1,padx=10,pady=2)

         # Subject
        subject_label=Label(class_Student_frame,text="Subject:",font=("times new roman", 12, "bold"),bg="white")
        subject_label.grid(row=3,column=2,padx=10,pady=2)

        subject_entry=ttk.Entry(class_Student_frame,width=15,textvariable=self.var_subject,font=("times new roman", 12, "bold"))
        subject_entry.grid(row=3,column=3,padx=10)

        # radio buttons
        self.var_radio1=StringVar()
        Radiobutton1=ttk.Radiobutton(class_Student_frame,variable=self.var_radio1,text="Take Photo Sample",value="Yes")
        Radiobutton1.grid(row=6,column=0)

        Radiobutton2=ttk.Radiobutton(class_Student_frame,variable=self.var_radio1,text="No Photo Sample",value="No")
        Radiobutton2.grid(row=6,column=1)

        # button frame
        btn_frame = Frame(main_frame, bd=2, relief=RIDGE,bg=("white"))
        btn_frame.place(x=30, y=387, width=550, height=35)

        save_btn=Button(btn_frame,text="Save",width=14,command=self.add_data,font=("times new roman", 12, "bold"),bg="blue",fg="white")
        save_btn.grid(row=0,column=0)

        update_btn=Button(btn_frame,text="Update",command=self.update_data,width=14,font=("times new roman", 12, "bold"),bg="blue",fg="white")
        update_btn.grid(row=0,column=1)
        
        Delete_btn=Button(btn_frame,text="Delete",width=14,command=self.delete_data,font=("times new roman", 12, "bold"),bg="blue",fg="white")
        Delete_btn.grid(row=0,column=2)
        
        reset_btn=Button(btn_frame,text="Reset",width=15,command=self.reset_data,font=("times new roman", 12, "bold"),bg="blue",fg="white")
        reset_btn.grid(row=0,column=3)

        btn_frame = Frame(main_frame, bd=2, relief=RIDGE,bg=("white"))
        btn_frame.place(x=30, y=420, width=550, height=35)


        take_photo_btn=Button(btn_frame,text="Take Photo Sample",width=30,command=self.generate_dataset,font=("times new roman", 12, "bold"),bg="blue",fg="white")
        take_photo_btn.grid(row=0,column=0)

        update_photo_btn=Button(btn_frame,text="Update Photo Sample",width=30,font=("times new roman", 12, "bold"),bg="blue",fg="white")
        update_photo_btn.grid(row=0,column=1)
        
        
        # right label frame 
        Right_frame = LabelFrame(main_frame, bd=2, relief=RIDGE,bg=("white"), text="Student Details",font=("times new roman", 12, "bold") )
        Right_frame.place(x=615, y=10, width=580, height=450)


        img_right = Image.open(r"C:\Users\A\OneDrive\Desktop\Project 1\Face recognition\student 2.jpg")
        img_right = img_right.resize((560, 110))
        self.photoimg_right = ImageTk.PhotoImage(img_right)

        bg_img = Label(Right_frame, image=self.photoimg_right)  
        bg_img.place(x=5, y=0, width=560, height=100)

        #==========Serach System===========
        search_frame = Frame(Right_frame, bd=2, relief=RIDGE,bg=("white"))
        search_frame.place(x=8, y=110, width=565, height=40)

        search_ladel=Label(search_frame,text="Search By:",font=("times new roman", 12, "bold"),bg="white")
        search_ladel.grid(row=0,column=0,padx=10,pady=5)

        search_combo=ttk.Combobox(search_frame,font=("times new roman", 12, "bold"),state="readonly",width=14 )
        search_combo["values"]=("Select","Roll_No","Phone_NO","Student Name","Subject")
        search_combo.current(0)
        search_combo.grid(row=0,column=1,padx=2,pady=1)

        search_entry=ttk.Entry(search_frame,width=12,font=("times new roman", 12, "bold"))
        search_entry.grid(row=0,column=2,padx=10)


        search_btn=Button(search_frame,text="Search",width=10,font=("times new roman", 12, "bold"),bg="blue",fg="white")
        search_btn.grid(row=0,column=3)

        showAll_btn=Button(search_frame,text="Show All",width=10,font=("times new roman", 12, "bold"),bg="blue",fg="white")
        showAll_btn.grid(row=0,column=4,padx=2)


        #==========Table Frame==============
        table_frame = Frame(Right_frame, bd=2, relief=RIDGE,bg=("white"))
        table_frame.place(x=5, y=155, width=565, height=270)

        scroll_x=ttk.Scrollbar(table_frame,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(table_frame,orient=VERTICAL)

        self.student_table=ttk.Treeview(table_frame,column=("Dep","course","year","sem","id","name","roll","gender","Dob","email","phone","subject","photo"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)

        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)
        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)


       
        self.student_table.heading("Dep",text="Department")
        self.student_table.heading("course",text="Course")
        self.student_table.heading("year",text="Year")
        self.student_table.heading("sem",text="Semester")
        self.student_table.heading("id",text="StudentId")
        self.student_table.heading("name",text="Name")
        self.student_table.heading("roll",text="Roll No")
        self.student_table.heading("gender",text="Gender")
        self.student_table.heading("Dob",text="DOB")
        self.student_table.heading("email",text="Email")
        self.student_table.heading("phone",text="Phone No")
        self.student_table.heading("subject",text="Subject")
        self.student_table.heading("photo", text="Photo Sample")

        self.student_table["show"]="headings"

        
        self.student_table.column("Dep",width=100)
        self.student_table.column("course",width=100)
        self.student_table.column("year",width=100)
        self.student_table.column("sem",width=100)
        self.student_table.column("id",width=100)
        self.student_table.column("name",width=100)
        self.student_table.column("roll",width=100)
        self.student_table.column("gender",width=100)
        self.student_table.column("Dob",width=100)
        self.student_table.column("email",width=100)
        self.student_table.column("phone",width=100)
        self.student_table.column("subject",width=100)
        self.student_table.column("photo", width=150)

        self.student_table.pack(fill=BOTH,expand=1)
      


      

        # Bind treeview click
        self.student_table.bind("<ButtonRelease>", self.get_cursor)

       

        # Fetch initial data
        self.fetch_data()

    # ==========function=========

    def add_data(self):
        if (
            self.var_Dep.get() == "Select Department"
            or self.var_name.get() == ""
            or self.var_std_id.get() == ""
        ):
            messagebox.showerror("Error", "All Fields are required", parent=self.root)
        else:
            try:
                conn = mysql.connector.connect(
                    host="localhost", username="root", password="Arvind@2006", database="face_recognation"
                )
                my_cursor = conn.cursor()
                my_cursor.execute(
                    "INSERT INTO student (Dep, course, year, semester, student_id, name, roll, gender, Dob, email, phone, subject, photo) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",
                    (
                                                                                                    self.var_Dep.get(),
                                                                                                    self.var_course.get(),
                                                                                                    self.var_year.get(),
                                                                                                    self.var_semester.get(),
                                                                                                    self.var_std_id.get(),
                                                                                                    self.var_name.get(),
                                                                                                    self.var_roll.get(),
                                                                                                    self.var_gender.get(),
                                                                                                    self.var_Dob.get(),
                                                                                                    self.var_email.get(),
                                                                                                    self.var_phone.get(),
                                                                                                    self.var_subject.get(),
                                                                                                    self.var_radio1.get(),
                                                                                                    
                    ),
                )
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success", "Student data added successfully", parent=self.root)
            except Exception as es:
                messagebox.showerror("Error", f"Due to: {str(es)}", parent=self.root)

    def fetch_data(self):
        try:
            conn = mysql.connector.connect(
                host="localhost", user="root", password="Arvind@2006", database="face_recognation"
            )
            my_cursor = conn.cursor()
            my_cursor.execute("SELECT * FROM student")
            data = my_cursor.fetchall()

            if len(data) != 0:
                self.student_table.delete(*self.student_table.get_children())
                for row in data:
                    self.student_table.insert("", END, values=row)
                conn.commit()
            conn.close()
        except Exception as es:
            messagebox.showerror("Error", f"Due to: {str(es)}", parent=self.root)

    def get_cursor(self, event=""):
        cursor_row = self.student_table.focus()
        content = self.student_table.item(cursor_row)
        data = content["values"]

        if data:
            self.var_Dep.set(data[0])
            self.var_course.set(data[1])
            self.var_year.set(data[2])
            self.var_semester.set(data[3])
            self.var_std_id.set(data[4])
            self.var_name.set(data[5])
            self.var_roll.set(data[6])
            self.var_gender.set(data[7])
            self.var_Dob.set(data[8])
            self.var_email.set(data[9])
            self.var_phone.set(data[10])
            self.var_subject.set(data[11])
            self.var_radio1.set(data[12])
           


    def update_data(self):
        if self.var_std_id.get() == "":
            messagebox.showerror("Error", "Please select a student from the table to update", parent=self.root)
        else:
            try:
                Update = messagebox.askyesno("Update", "Do you want to update this student data?", parent=self.root)
                if Update > 0:
                    conn = mysql.connector.connect(
                        host="localhost", user="root", password="Arvind@2006", database="face_recognation"
                    )
                    my_cursor = conn.cursor()
                    my_cursor.execute(
                        "UPDATE student SET Dep=%s, course=%s, year=%s, semester=%s, name=%s, roll=%s, gender=%s, Dob=%s, email=%s, phone=%s, subject=%s, photo=%s WHERE student_id=%s",
                        (
                            self.var_Dep.get(),
                            self.var_course.get(),
                            self.var_year.get(),
                            self.var_semester.get(),
                            self.var_name.get(),
                            self.var_roll.get(),
                            self.var_gender.get(),
                            self.var_Dob.get(),
                            self.var_email.get(),
                            self.var_phone.get(),
                            self.var_subject.get(),
                            self.var_radio1.get(),
                            self.var_std_id.get(),
                        ),
                    )
                else:
                    if not Update:
                        return
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success", "Student data updated successfully", parent=self.root)
            except Exception as es:
                messagebox.showerror("Error", f"Due to: {str(es)}", parent=self.root)

    def delete_data(self):
        if self.var_std_id.get() == "":
            messagebox.showerror("Error", "Student ID must be required for deletion", parent=self.root)
        else:
            try:
                delete = messagebox.askyesno("Delete", "Do you want to delete this student?", parent=self.root)
                if delete > 0:
                    conn = mysql.connector.connect(
                        host="localhost", user="root", password="Arvind@2006", database="face_recognation"
                    )
                    my_cursor = conn.cursor()
                    sql = "DELETE FROM student WHERE student_id=%s"
                    val = (self.var_std_id.get(),)
                    my_cursor.execute(sql, val)
                else:
                    if not delete:
                        return
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Delete", "Student deleted successfully", parent=self.root)
            except Exception as es:
                messagebox.showerror("Error", f"Due to: {str(es)}", parent=self.root)

    def reset_data(self):
        self.var_Dep.set("Select Department")
        self.var_course.set("Select Course")
        self.var_year.set("Select Year")
        self.var_semester.set("Select Semester")
        self.var_std_id.set("")
        self.var_name.set("")
        self.var_roll.set("")
        self.var_gender.set("Select Gender")
        self.var_Dob.set("")
        self.var_email.set("")
        self.var_phone.set("")
        self.var_subject.set("")
        self.var_radio1.set("")

   

     #======Generate data set or take photo samples======
    def generate_dataset(self):
        if self.var_std_id.get() == "":
            messagebox.showerror("Error", "Please select a student from the table to update", parent=self.root)
        else:
            try:
                conn = mysql.connector.connect(
                    host="localhost", user="root", password="Arvind@2006", database="face_recognation"
                )
                my_cursor = conn.cursor()
                # Update student details
                my_cursor.execute(
                    "UPDATE student SET Dep=%s, course=%s, year=%s, semester=%s, name=%s, roll=%s, gender=%s, Dob=%s, email=%s, phone=%s, subject=%s, photo=%s WHERE student_id=%s",
                    (
                        self.var_Dep.get(),
                        self.var_course.get(),
                        self.var_year.get(),
                        self.var_semester.get(),
                        self.var_name.get(),
                        self.var_roll.get(),
                        self.var_gender.get(),
                        self.var_Dob.get(),
                        self.var_email.get(),
                        self.var_phone.get(),
                        self.var_subject.get(),
                        self.var_radio1.get(),
                        self.var_std_id.get(),
                    ),
                )
                conn.commit()
                self.fetch_data()
                self.reset_data()
                conn.close()

                # Load Haar Cascade
                face_classifier = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

                def face_cropped(img):
                    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                    faces = face_classifier.detectMultiScale(gray, 1.3, 5)
                    if len(faces) == 0:
                        return None
                    for (x, y, w, h) in faces:
                        return img[y:y+h, x:x+w]

                cap = cv2.VideoCapture(0)
                img_id = 0
                while True:
                    ret, frame = cap.read()
                    if not ret:
                        messagebox.showerror("Error", "Failed to read from the webcam.", parent=self.root)
                        break

                    cropped = face_cropped(frame)
                    if cropped is not None:
                        img_id += 1
                        face = cv2.resize(cropped, (450, 450))
                        face = cv2.cvtColor(face, cv2.COLOR_BGR2GRAY)
                        file_path = f"data/user.{str(self.var_std_id.get())}.{str(img_id)}.jpg"
                        cv2.imwrite(file_path, face)
                        cv2.putText(face, str(img_id), (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
                        cv2.imshow("Capturing Faces - Press ESC to stop", face)
                    else:
                        continue

                    key = cv2.waitKey(1) & 0xFF
                    if key == 27 or img_id >= 100:
                        break
                

                cap.release()
                cv2.destroyAllWindows()
                messagebox.showinfo("Success", "Dataset generation completed successfully!", parent=self.root)
            except Exception as es:
                messagebox.showerror("Error", f"Due to: {str(es)}", parent=self.root)
   
   




if __name__ == "__main__":
    root = Tk()
    obj = Student(root)
    root.mainloop()
