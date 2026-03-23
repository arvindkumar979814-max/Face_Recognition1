from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
import os
import cv2
import numpy as np
import re

class Train:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1350x750")
        self.root.title("Face Recognition System")

        title_lbl = Label(self.root, text="TRAIN DATA SET", font=("times new roman", 30, "bold"), bg="white", fg="red")
        title_lbl.place(x=0, y=0, width=1300, height=45)

        try:
            img3 = Image.open(r"C:\Users\A\OneDrive\Desktop\Project 1\Face recognition\HA.jpg").resize((1300, 280))
            self.photoimg3 = ImageTk.PhotoImage(img3)
            bg_img = Label(self.root, image=self.photoimg3)
            bg_img.place(x=0, y=50, width=1300, height=280)
        except Exception as e:
            messagebox.showerror("Error", f"Header image not found:\n{e}")

        btn_frame = Frame(self.root, bd=2, relief=RIDGE, bg="white")
        btn_frame.place(x=0, y=310, width=1300, height=35)

        Train_btn = Button(btn_frame, text="TRAIN DATA", width=90, command=self.train_classifier,font=("times new roman", 17, "bold"), bg="red", fg="white")
        Train_btn.grid(row=0, column=0)

        try:
            img = Image.open(r"C:\Users\A\OneDrive\Desktop\Project 1\Face recognition\photo.jpg").resize((1300, 290))
            self.photoimg = ImageTk.PhotoImage(img)
            bg_img2 = Label(self.root, image=self.photoimg)
            bg_img2.place(x=0, y=345, width=1300, height=290)
        except Exception as e:
            messagebox.showerror("Error", f"Footer image not found:\n{e}")

    #=========== Train Function ==========
    def train_classifier(self):
        data_dir = "data"
        if not os.path.exists(data_dir) or len(os.listdir(data_dir)) == 0:
            messagebox.showerror("Error", "No data found in the 'data' folder for training.")
            return

        path = [os.path.join(data_dir, file) for file in os.listdir(data_dir) if file.lower().endswith(('.jpg', '.png', '.jpeg'))]
        faces = []
        ids = []

        for image_path in path:
            try:
                img = Image.open(image_path).convert('L')
                imageNp = np.array(img, 'uint8')
                filename = os.path.split(image_path)[1]
        
                match = re.search(r"(\d+)", filename)
                if match:
                    id = int(match.group(1))
                else:
                    messagebox.showwarning("Warning", f"Skipping file {filename}: cannot extract valid ID.")
                    continue

                faces.append(imageNp)
                ids.append(id)
                cv2.imshow("Training", imageNp)
                cv2.waitKey(1)
            except Exception as e:
                messagebox.showwarning("Warning", f"Skipping file {image_path} due to error:\n{e}")
                continue


        if not faces or not ids:
            messagebox.showerror("Error", "No valid training data found after scanning the folder.")
            cv2.destroyAllWindows()
            return

        ids = np.array(ids)

        try:
            clf = cv2.face.LBPHFaceRecognizer_create()
        except AttributeError:
            messagebox.showerror("Error", "cv2.face module not found.\nInstall using:\npip install opencv-contrib-python")
            cv2.destroyAllWindows()
            return

        clf.train(faces, ids)
        clf.write( "classifier.xml")

        cv2.destroyAllWindows()
        messagebox.showinfo("Result", "Training datasets completed successfully and saved as classifier.xml!")


if __name__ == "__main__":
    root = Tk()
    obj = Train(root)
    root.mainloop()
