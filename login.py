from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
import mysql.connector
import bcrypt
from main import Face_Recognition_System

# ------------------ Database Connection ------------------
def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Arvind@2006",
        database="login_system"
    )

# ------------------ Main Application ------------------
class LoginApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Fancy Login & Sign-Up System")
        self.root.geometry("500x600")
        self.root.configure(bg="#da0f24")

        self.show_password = False

        # Title
        title = Label(root, text="Welcome", font=("Helvetica", 24, "bold"), bg="#045D89", fg="#333")
        title.pack(pady=20)

        # Frame
        self.frame = Frame(root, bg="white", bd=2, relief=RIDGE)
        self.frame.pack(pady=20, padx=20, fill=BOTH, expand=True)

        # Username
        lbl_user = Label(self.frame, text="Username", font=("Helvetica", 14), bg="white")
        lbl_user.pack(pady=(30, 5))
        self.entry_user = Entry(self.frame, font=("Helvetica", 14), bd=2, relief=SOLID)
        self.entry_user.pack(ipady=5, padx=40, fill=X)

        # Password
        lbl_pass = Label(self.frame, text="Password", font=("Helvetica", 14), bg="white")
        lbl_pass.pack(pady=(20, 5))
        pass_frame = Frame(self.frame, bg="white")
        pass_frame.pack(padx=40, fill=X)

        self.entry_pass = Entry(pass_frame, font=("Helvetica", 14), bd=2, relief=SOLID, show="*")
        self.entry_pass.pack(side=LEFT, ipady=5, fill=X, expand=True)

        self.toggle_btn = Button(pass_frame, text="Show", command=self.toggle_password, font=("Helvetica", 10), bg="#ddd")
        self.toggle_btn.pack(side=LEFT, padx=5)

        # Buttons
        login_btn = Button(self.frame, text="Login", font=("Helvetica", 14), bg="#07573b", fg="white", bd=0, command=self.login)
        login_btn.pack(pady=30, ipadx=10, ipady=5)

        signup_lbl = Label(self.frame, text="Don't have an account?", font=("Helvetica", 12), bg="white")
        signup_lbl.pack()
        signup_btn = Button(self.frame, text="Sign Up", font=("Helvetica", 12), bg="white", fg="#007acc", bd=0, command=self.open_signup)
        signup_btn.pack()

    def toggle_password(self):
        if self.show_password:
            self.entry_pass.config(show="*")
            self.toggle_btn.config(text="Show")
            self.show_password = False
        else:
            self.entry_pass.config(show="")
            self.toggle_btn.config(text="Hide")
            self.show_password = True

    def login(self):
        username = self.entry_user.get()
        password = self.entry_pass.get()

        if not username or not password:
            messagebox.showerror("Error", "All fields are required")
            return

        try:
            conn = connect_db()
            cursor = conn.cursor()
            cursor.execute("SELECT password FROM users WHERE username=%s", (username,))
            result = cursor.fetchone()
            conn.close()

            if result and bcrypt.checkpw(password.encode(), result[0].encode()):
                messagebox.showinfo("Success", "Login successful!")
            else:
                messagebox.showerror("Error", "Invalid username or password")

        except Exception as e:
            messagebox.showerror("Error", f"Database error: {str(e)}")

    def open_signup(self):
        signup_window = Toplevel(self.root)
        signup_window.title("Sign Up")
        signup_window.geometry("400x400")
        signup_window.configure(bg="#f0f4f8")

        # Title
        lbl_title = Label(signup_window, text="Create Account", font=("Helvetica", 20, "bold"), bg="#f0f4f8", fg="#333")
        lbl_title.pack(pady=20)

        # Username
        lbl_user = Label(signup_window, text="Username", font=("Helvetica", 14), bg="#f0f4f8")
        lbl_user.pack(pady=(10, 5))
        entry_user = Entry(signup_window, font=("Helvetica", 14), bd=2, relief=SOLID)
        entry_user.pack(ipady=5, padx=40, fill=X)

        # Password
        lbl_pass = Label(signup_window, text="Password", font=("Helvetica", 14), bg="#f0f4f8")
        lbl_pass.pack(pady=(20, 5))
        entry_pass = Entry(signup_window, font=("Helvetica", 14), bd=2, relief=SOLID, show="*")
        entry_pass.pack(ipady=5, padx=40, fill=X)

        def register():
            username = entry_user.get()
            password = entry_pass.get()

            if not username or not password:
                messagebox.showerror("Error", "All fields are required")
                return

            hashed_pw = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

            try:
                conn = connect_db()
                cursor = conn.cursor()
                cursor.execute("INSERT INTO users (username, password) VALUES (%s, %s)", (username, hashed_pw))
                conn.commit()
                conn.close()

                messagebox.showinfo("Success", "Account created successfully")
                signup_window.destroy()

            except mysql.connector.errors.IntegrityError:
                messagebox.showerror("Error", "Username already exists")
            except Exception as e:
                messagebox.showerror("Error", f"Database error: {str(e)}")

        btn_signup = Button(signup_window, text="Sign Up", font=("Helvetica", 14), bg="#28a745", fg="white", bd=0, command=register)
        btn_signup.pack(pady=30, ipadx=10, ipady=5)

# ------------------ Run Application ------------------
if __name__ == "__main__":
    root = Tk()
    app = LoginApp(root)
    root.mainloop()
