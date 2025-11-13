from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import mysql.connector
from hotel import HotelManagementSystem


class login_window:
    def __init__(self, root):
        self.root = root
        self.root.title("Login")
        self.root.geometry("1550x800+0+0")
        self.root.configure(bg="white")

        # ******** Background Image ********
        try:
            self.bg = Image.open(r"C:\Users\namra\OneDrive\Desktop\Hotel Management System\Images\login.jpg")
            self.bg = self.bg.resize((1550, 800), Image.Resampling.LANCZOS)
            self.bg = ImageTk.PhotoImage(self.bg)
            lbl_bg = Label(self.root, image=self.bg)
            lbl_bg.place(x=0, y=0, relwidth=1, relheight=1)
        except Exception as e:
            print("⚠️ Error loading background image:", e)
            self.root.configure(bg="#D0EAF6")

        # ******** Frame ********
        frame = Frame(self.root, bg="#CDEBF6")
        frame.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.25, relheight=0.6)

        # ******** Avatar ********
        try:
            img1 = Image.open(r"C:\Users\namra\OneDrive\Desktop\Hotel Management System\Images\avatar.jpg")
            img1 = img1.resize((100, 100), Image.Resampling.LANCZOS)
            self.photoimage1 = ImageTk.PhotoImage(img1)
            lblimg1 = Label(frame, image=self.photoimage1, bg="#CDEBF6", borderwidth=0)
            lblimg1.place(relx=0.5, rely=0.12, anchor="center")
        except:
            lblimg1 = Label(frame, text="👤", font=("Arial", 60), bg="#CDEBF6")
            lblimg1.place(relx=0.5, rely=0.12, anchor="center")

        # ******** Heading ********
        get_str = Label(frame, text="Get Started", font=("Product Sans", 22, "bold"), fg="#000000", bg="#CDEBF6")
        get_str.place(relx=0.5, rely=0.25, anchor="center")

        # ******** Username Label and Entry ********
        username_lbl = Label(frame, text="Username", font=("Product Sans", 13, "bold"), fg="#000000", bg="#CDEBF6")
        username_lbl.place(relx=0.1, rely=0.35)
        self.txtuser = ttk.Entry(frame, font=("Product Sans", 12))
        self.txtuser.place(relx=0.1, rely=0.40, relwidth=0.8)

        # ******** Password Label and Entry ********
        password_lbl = Label(frame, text="Password", font=("Product Sans", 13, "bold"), fg="#000000", bg="#CDEBF6")
        password_lbl.place(relx=0.1, rely=0.50)
        self.txtpass = ttk.Entry(frame, font=("Product Sans", 12), show="*")
        self.txtpass.place(relx=0.1, rely=0.55, relwidth=0.8)

        # ******** Login Button ********
        btn_login = Button(
            frame,
            command=self.login,
            text="Login",
            font=("Product Sans", 15, "bold"),
            bd=0,
            relief=FLAT,
            fg="white",
            bg="#0568FD",
            activeforeground="white",
            activebackground="#0048FF",
            cursor="hand2"
        )
        btn_login.place(relx=0.1, rely=0.68, relwidth=0.8, relheight=0.1)

        # ******** Register Button ********
        btn_register = Button(
            frame,
            command=self.open_register,
            text="New User Register",
            font=("Product Sans", 10, "bold"),
            borderwidth=0,
            fg="#000000",
            bg="#CDEBF6",
            activeforeground="#000000",
            activebackground="#CDEBF6",
            cursor="hand2"
        )
        btn_register.place(relx=0.1, rely=0.83, relwidth=0.5)

        # ******** Forget Password Button ********
        btn_forget = Button(
            frame,
            text="Forget Password?",
            font=("Product Sans", 10, "bold"),
            borderwidth=0,
            fg="#000000",
            bg="#CDEBF6",
            activeforeground="#000000",
            activebackground="#CDEBF6",
            cursor="hand2"
        )
        btn_forget.place(relx=0.55, rely=0.83, relwidth=0.35)

        # ******** Icons beside Username and Password ********
        try:
            # Username icon
            img2 = Image.open(r"C:\Users\namra\OneDrive\Desktop\Hotel Management System\Images\username.jpg")
            img2 = img2.resize((25, 25), Image.Resampling.LANCZOS)
            self.photoimage2 = ImageTk.PhotoImage(img2)
            lblimg2 = Label(frame, image=self.photoimage2, bg="#CDEBF6", borderwidth=0)
            lblimg2.place(relx=0.02, rely=0.40, anchor="w")

            # Password icon
            img3 = Image.open(r"C:\Users\namra\OneDrive\Desktop\Hotel Management System\Images\password.jpg")
            img3 = img3.resize((25, 25), Image.Resampling.LANCZOS)
            self.photoimage3 = ImageTk.PhotoImage(img3)
            lblimg3 = Label(frame, image=self.photoimage3, bg="#CDEBF6", borderwidth=0)
            lblimg3.place(relx=0.02, rely=0.55, anchor="w")
        except Exception as e:
            print("⚠️ Error loading icons:", e)

    # ******** Login Function ********
    # Login button callback
    def login(self):
        username = self.txtuser.get()
        password = self.txtpass.get()

        if username == "" or password == "":
            messagebox.showerror("Error", "All fields are required", parent=self.root)
            return

        try:
            
            conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="Krutika#2004",
                database="management"
            )
            cursor = conn.cursor()
            cursor.execute(
                "SELECT * FROM user WHERE username=%s AND password=%s",
                (username, password)
            )
            row = cursor.fetchone()
            conn.close()

            if row:
                messagebox.showinfo("Success", f"Welcome {row[1]}!", parent=self.root)
                self.root.destroy()
                main_root=Tk()
                app=HotelManagementSystem(main_root)
                main_root.mainloop()
            # open dashboard here
            else:
                messagebox.showerror("Error", "Invalid Username/Password", parent=self.root)
                self.txtuser.delete(0, END)
                self.txtpass.delete(0, END)

        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"Error: {err}", parent=self.root)




    # ******** Open Register Window ********
    def open_register(self):
        self.root.destroy()
        import register
        register.open_register_window()


# ******** Main ********
if __name__ == "__main__":
    root = Tk()
    obj = login_window(root)
    root.mainloop()


def open_login_window():
    root = Tk()
    obj = login_window(root)
    root.mainloop()

        