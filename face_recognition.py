from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
import os
import cv2
import numpy as np
import mysql.connector
from datetime import datetime

class Face:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1350x750")
        self.root.title("Face Recognition System")

        title_lbl = Label(self.root, text="FACE RECOGNITION", font=("times new roman", 30, "bold"), bg="white", fg="red")
        title_lbl.place(x=0, y=0, width=1300, height=45)

        # left label frame
        Left_frame = LabelFrame(self.root, bd=2, relief=RIDGE, bg="white", font=("times new roman", 12, "bold"))
        Left_frame.place(x=0, y=40, width=450, height=670)

        img_left = Image.open(r"C:\Users\A\OneDrive\Desktop\Project 1\Face recognition\face detector.jpg")
        img_left = img_left.resize((450, 650))
        self.photoimg_left = ImageTk.PhotoImage(img_left)

        bg_img = Label(Left_frame, image=self.photoimg_left)
        bg_img.place(x=5, y=0, width=450, height=650)

        # right label frame
        right_frame = LabelFrame(self.root, bd=2, relief=RIDGE, bg="white", font=("times new roman", 12, "bold"))
        right_frame.place(x=450, y=40, width=820, height=670)

        img_left1 = Image.open(r"C:\Users\A\OneDrive\Desktop\Project 1\Face recognition\atta.png")
        img_left1 = img_left1.resize((820, 650))
        self.photoimg_left1 = ImageTk.PhotoImage(img_left1)

        bg_img = Label(right_frame, image=self.photoimg_left1)
        bg_img.place(x=0, y=0, width=820, height=650)

        b1_1 = Button(bg_img, text="Face Detector", cursor="hand2", command=self.face_recog,font=("times new roman", 15, "bold"), bg="darkblue", fg="white")
        b1_1.place(x=320, y=470, width=250, height=40)

    # =============face recognition============
    def face_recog(self):
        def draw_boundary(img, classifier, scaleFactor, minNeighbors, color, text, clf, cursor):
            gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            features = classifier.detectMultiScale(gray_image, scaleFactor, minNeighbors)
            coord = []

            for (x, y, w, h) in features:
                cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 3)
                id, predict = clf.predict(gray_image[y:y + h, x:x + w])
                confidence = int(100 * (1 - predict / 300))

                cursor.execute("SELECT name FROM student WHERE student_id=%s", (id,))
                n_fetch = cursor.fetchone()
                n = "+".join(n_fetch) if n_fetch else "Arvind Kumar"

                cursor.execute("SELECT roll FROM student WHERE student_id=%s", (id,))
                r_fetch = cursor.fetchone()
                r = "+".join(r_fetch) if r_fetch else "21"

                cursor.execute("SELECT Dep FROM student WHERE student_id=%s", (id,))
                d_fetch = cursor.fetchone()
                d = "+".join(d_fetch) if d_fetch else "ICFAI Tech School"
 
                cursor.execute("SELECT name, roll, Dep FROM student WHERE student_id=%s", (id,))
                fetch = cursor.fetchone()
                if fetch:
                    n, r, d = fetch
                else:
                    n, r, d = "Arvind Kumar", "21", "ICFAI Tech School"
            
                 



                if confidence >= 80:
                    cv2.putText(img, f"Roll: {r}", (x, y - 55), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                    cv2.putText(img, f"Name: {n}", (x, y - 30), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                    cv2.putText(img, f"Dep: {d}", (x, y - 5), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)
                else:
                    cv2.rectangle(img, (x, y), (x + w, y + h), (0, 0, 255), 3)
                    cv2.putText(img, "Unknown Face", (x, y - 5), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)

            return coord

        def recognize(img, clf, faceCascade, cursor):
            coord = draw_boundary(img, faceCascade, 1.1, 10, (255, 255, 255), "Face", clf, cursor)
            return img

        # Connect once before looping
        try:
            conn = mysql.connector.connect(host="localhost", user="root", password="Arvind@2006", database="face_recognation")
            my_cursor = conn.cursor()
        except mysql.connector.Error as e:
            messagebox.showerror("Database Connection Error", f"Error: {str(e)}")
            return

        faceCascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.read("classifier.xml")

        video_cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)


        while True:
            ret, img = video_cap.read()
            img = recognize(img, clf, faceCascade, my_cursor)
            cv2.imshow("Welcome To Face Recognition", img)

            if cv2.waitKey(1) == 13:  # Press Enter to exit
                break

        video_cap.release()
        cv2.destroyAllWindows()
        conn.close()  # Properly close the database connection


if __name__ == "__main__":
    root = Tk()
    obj = Face(root)
    root.mainloop()
