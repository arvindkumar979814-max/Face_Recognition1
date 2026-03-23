from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import os
import csv
from tkinter import filedialog

mydata = []

class Attendance:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1350x750")
        self.root.title("Face Recognition System")

        # Top images
        img = Image.open(r"C:\Users\A\OneDrive\Desktop\Project 1\Face recognition\student 1.jpg").resize((640, 130))
        self.photoimg = ImageTk.PhotoImage(img)
        Label(self.root, image=self.photoimg).place(x=0, y=0, width=640, height=130)

        img1 = Image.open(r"C:\Users\A\OneDrive\Desktop\Project 1\Face recognition\student 2.jpg").resize((640, 130))
        self.photoimg1 = ImageTk.PhotoImage(img1)
        Label(self.root, image=self.photoimg1).place(x=640, y=0, width=640, height=130)

        img3 = Image.open(r"C:\Users\A\OneDrive\Desktop\Project 1\Face recognition\bioground.jpg").resize((1300, 610))
        self.photoimg3 = ImageTk.PhotoImage(img3)
        bg_img = Label(self.root, image=self.photoimg3)
        bg_img.place(x=0, y=130, width=1300, height=610)

        title_lbl = Label(bg_img, text="STUDENT ATTENDANCE MANAGEMENT SYSTEM",
                          font=("times new roman", 30, "bold"), bg="white", fg="darkgreen")
        title_lbl.place(x=0, y=0, width=1300, height=45)

        main_frame = Frame(bg_img, bd=2)
        main_frame.place(x=30, y=50, width=1220, height=470)

        # left frame
        Left_frame = LabelFrame(main_frame, bd=2, relief=RIDGE, bg="white",
                                text="Student Information", font=("times new roman", 12, "bold"))
        Left_frame.place(x=15, y=10, width=580, height=450)

        img_left = Image.open(r"C:\Users\A\OneDrive\Desktop\Project 1\Face recognition\student 1.jpg").resize((560, 100))
        self.photoimg_left = ImageTk.PhotoImage(img_left)
        Label(Left_frame, image=self.photoimg_left).place(x=5, y=0, width=560, height=100)

        class_Student_frame = LabelFrame(main_frame, bd=2, relief=RIDGE, bg="white",
                                         text="Class Student Information", font=("times new roman", 12, "bold"))
        class_Student_frame.place(x=25, y=130, width=560, height=320)

        # Form fields with self variables for reset/update
        Label(class_Student_frame, text="Employee Id:", font=("times new roman", 12, "bold"), bg="white").grid(row=0, column=0, padx=5, pady=5)
        self.EmployeeId_entry = ttk.Entry(class_Student_frame, width=15, font=("times new roman", 12, "bold"))
        self.EmployeeId_entry.grid(row=0, column=1, padx=5, pady=5)

        Label(class_Student_frame, text="Roll No:", font=("times new roman", 12, "bold"), bg="white").grid(row=0, column=2, padx=5, pady=5)
        self.roll_no_entry = ttk.Entry(class_Student_frame, width=15, font=("times new roman", 12, "bold"))
        self.roll_no_entry.grid(row=0, column=3, padx=5, pady=5)

        Label(class_Student_frame, text="Name:", font=("times new roman", 12, "bold"), bg="white").grid(row=1, column=0, padx=5, pady=5)
        self.Name_entry = ttk.Entry(class_Student_frame, width=15, font=("times new roman", 12, "bold"))
        self.Name_entry.grid(row=1, column=1, padx=5, pady=5)

        Label(class_Student_frame, text="Department", font=("times new roman", 12, "bold"), bg="white").grid(row=1, column=2, padx=5, pady=5)
        self.dep_combo = ttk.Combobox(class_Student_frame, font=("times new roman", 12, "bold"), state="readonly", width=13)
        self.dep_combo["values"] = ("Select Department", "ICFAIManagement School", "ICFAI Tech School", "ICFAI LAW School")
        self.dep_combo.current(0)
        self.dep_combo.grid(row=1, column=3, padx=5, pady=5)

        Label(class_Student_frame, text="Date:", font=("times new roman", 12, "bold"), bg="white").grid(row=2, column=0, padx=5, pady=5)
        self.Date_entry = ttk.Entry(class_Student_frame, width=15, font=("times new roman", 12, "bold"))
        self.Date_entry.grid(row=2, column=1, padx=5, pady=5)

        Label(class_Student_frame, text="Time:", font=("times new roman", 12, "bold"), bg="white").grid(row=2, column=2, padx=5, pady=5)
        self.Time_entry = ttk.Entry(class_Student_frame, width=15, font=("times new roman", 12, "bold"))
        self.Time_entry.grid(row=2, column=3, padx=5, pady=5)

        Label(class_Student_frame, text="Attendance", font=("times new roman", 12, "bold"), bg="white").grid(row=3, column=0, padx=5, pady=5)
        self.Attendance_combo = ttk.Combobox(class_Student_frame, font=("times new roman", 12, "bold"), state="readonly", width=13)
        self.Attendance_combo["values"] = ("Status", "Present", "Absent")
        self.Attendance_combo.current(0)
        self.Attendance_combo.grid(row=3, column=1, padx=5, pady=5)

        # Button Frame
        btn_frame = Frame(main_frame, bd=2, relief=RIDGE, bg="white")
        btn_frame.place(x=30, y=387, width=550, height=35)

        Button(btn_frame, text="Import csv", command=self.importCsv, width=14, font=("times new roman", 12, "bold"), bg="blue", fg="white").grid(row=0, column=0)
        Button(btn_frame, text="Export csv", command=self.exportCsv, width=14, font=("times new roman", 12, "bold"), bg="blue", fg="white").grid(row=0, column=1)
        Button(btn_frame, text="Update", command=self.update_data, width=14, font=("times new roman", 12, "bold"), bg="blue", fg="white").grid(row=0, column=2)
        Button(btn_frame, text="Reset", command=self.reset_data, width=15, font=("times new roman", 12, "bold"), bg="blue", fg="white").grid(row=0, column=3)

        # Right Frame
        Right_frame = LabelFrame(main_frame, bd=2, relief=RIDGE, bg="white", text="Student Details", font=("times new roman", 12, "bold"))
        Right_frame.place(x=615, y=10, width=580, height=450)

        table_frame = Frame(Right_frame, bd=2, relief=RIDGE, bg="white")
        table_frame.place(x=5, y=0, width=560, height=400)

        scroll_x = ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_frame, orient=VERTICAL)

        self.Student_Details = ttk.Treeview(table_frame,
                                            columns=("Id", "roll", "name", "department", "time", "date", "attendance"),
                                            xscrollcommand=scroll_x.set,
                                            yscrollcommand=scroll_y.set)

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_x.config(command=self.Student_Details.xview)
        scroll_y.config(command=self.Student_Details.yview)

        self.Student_Details.heading("Id", text="Attendance Id")
        self.Student_Details.heading("roll", text="Roll")
        self.Student_Details.heading("name", text="Name")
        self.Student_Details.heading("department", text="Department")
        self.Student_Details.heading("time", text="Time")
        self.Student_Details.heading("date", text="Date")
        self.Student_Details.heading("attendance", text="Attendance")

        self.Student_Details["show"] = "headings"

        for col in ("Id", "roll", "name", "department", "time", "date", "attendance"):
            self.Student_Details.column(col, width=100)

        self.Student_Details.pack(fill=BOTH, expand=1)

    def fetchData(self, rows):
        self.Student_Details.delete(*self.Student_Details.get_children())
        for i in rows:
            self.Student_Details.insert("", END, values=i)

    def importCsv(self):
        global mydata
        mydata.clear()
        fln = filedialog.askopenfilename(initialdir=os.getcwd(), title="Open CSV",
                                         filetypes=(("CSV File", "*.csv"), ("All Files", "*.*")), parent=self.root)
        with open(fln) as myfile:
            csvread = csv.reader(myfile, delimiter=",")
            for i in csvread:
                mydata.append(i)
            self.fetchData(mydata)

    def exportCsv(self):
        try:
            if len(mydata) < 1:
                messagebox.showerror("No Data", "No data found to export", parent=self.root)
                return False
            fln = filedialog.asksaveasfilename(initialdir=os.getcwd(), title="Save CSV",
                                               defaultextension=".csv",
                                               filetypes=(("CSV File", "*.csv"), ("All Files", "*.*")), parent=self.root)
            with open(fln, mode="w", newline="") as myfile:
                exp_write = csv.writer(myfile, delimiter=",")
                for i in mydata:
                    exp_write.writerow(i)
                messagebox.showinfo("Data Exported", "Your data exported successfully!", parent=self.root)
        except Exception as es:
            messagebox.showerror("Error", f"Due To: {str(es)}", parent=self.root)

    def reset_data(self):
        self.EmployeeId_entry.delete(0, END)
        self.roll_no_entry.delete(0, END)
        self.Name_entry.delete(0, END)
        self.dep_combo.current(0)
        self.Date_entry.delete(0, END)
        self.Time_entry.delete(0, END)
        self.Attendance_combo.current(0)

    def update_data(self):
        selected = self.Student_Details.focus()
        if not selected:
            messagebox.showerror("Error", "Please select a row to update", parent=self.root)
            return
        data = (
            self.EmployeeId_entry.get(),
            self.roll_no_entry.get(),
            self.Name_entry.get(),
            self.dep_combo.get(),
            self.Time_entry.get(),
            self.Date_entry.get(),
            self.Attendance_combo.get()
        )
        self.Student_Details.item(selected, values=data)
        messagebox.showinfo("Success", "Record updated successfully", parent=self.root)

        def exportCsv(self):
            try:
                if len(mydata) < 1:
                    messagebox.showerror("No Data", "No data found to export", parent=self.root)
                    return False

                # Automatic save path
                save_path = os.path.join(os.getcwd(), "arvind.csv")

                with open(save_path, mode="w", newline="") as myfile:
                    exp_write = csv.writer(myfile, delimiter=",")
                    for i in mydata:
                        exp_write.writerow(i)
                messagebox.showinfo("Data Exported", f"Your data exported successfully to {save_path}", parent=self.root)

            except Exception as es:
                messagebox.showerror("Error", f"Due To: {str(es)}", parent=self.root)


if __name__ == "__main__":
    root = Tk()
    obj = Attendance(root)
    root.mainloop()
