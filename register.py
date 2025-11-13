from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import mysql.connector

class register_window:
    def __init__(self, root):
        self.root = root
        self.root.title("Register")
        self.root.geometry("1550x800+0+0")
    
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

        # ************* Left Image Section *************
        try:
            self.left_img = Image.open(r"C:\Users\namra\OneDrive\Desktop\Hotel Management System\Images\hotelimg.jpg")
            self.left_img = self.left_img.resize((500, 550), Image.Resampling.LANCZOS)
            self.left_photo = ImageTk.PhotoImage(self.left_img)

            lbl_left = Label(self.root, image=self.left_photo, bg="white")
            lbl_left.place(relx=0.05, rely=0.5, anchor="w", relwidth=0.35, relheight=0.7)
        except Exception as e:
            print("⚠️ Error loading left image:", e)
            lbl_left = Label(self.root, bg="#B9E2E2")
            lbl_left.place(relx=0.05, rely=0.5, anchor="w", relwidth=0.35, relheight=0.7)

        # ************* Right Registration Frame *************
        frame = Frame(self.root, bg="#CDEBF6")
        frame.place(relx=0.65, rely=0.5, anchor="center", relwidth=0.45, relheight=0.7)

        # Title
        register_lbl = Label(frame, text="REGISTER HERE", font=("Product Sans", 26, "bold"), fg="#000000", bg="#CDEBF6")
        register_lbl.place(relx=0.5, rely=0.1, anchor="center")

        # Avatar (👤)
        try:
            img1 = Image.open(r"C:\Users\namra\OneDrive\Desktop\Hotel Management System\Images\avatar.jpg")
            img1 = img1.resize((80, 80), Image.Resampling.LANCZOS)
            self.photoimage1 = ImageTk.PhotoImage(img1)
            lblimg1 = Label(frame, image=self.photoimage1, bg="#CDEBF6", borderwidth=0)
            lblimg1.place(relx=0.5, rely=0.23, anchor="center")
        except:
            lblimg1 = Label(frame, text="👤", font=("Arial", 60), bg="#CDEBF6")
            lblimg1.place(relx=0.5, rely=0.23, anchor="center")
            print("Please check the path for your avatar image.")

        # ************* Form Fields *************
        # First Name
        fname_lbl = Label(frame, text="First Name", font=("Product Sans", 12, "bold"), bg="#CDEBF6", fg="#000000")
        fname_lbl.place(relx=0.07, rely=0.35)
        self.txt_fname = ttk.Entry(frame, font=("Product Sans", 12))
        self.txt_fname.place(relx=0.07, rely=0.40, relwidth=0.4)

        # Last Name
        lname_lbl = Label(frame, text="Last Name", font=("Product Sans", 12, "bold"), bg="#CDEBF6", fg="#000000")
        lname_lbl.place(relx=0.55, rely=0.35)
        self.txt_lname = ttk.Entry(frame, font=("Product Sans", 12))
        self.txt_lname.place(relx=0.55, rely=0.40, relwidth=0.38)

        # Username
        username_lbl = Label(frame, text="Username", font=("Product Sans", 12, "bold"), bg="#CDEBF6", fg="#000000")
        username_lbl.place(relx=0.07, rely=0.50)
        self.txtuser = ttk.Entry(frame, font=("Product Sans", 12))
        self.txtuser.place(relx=0.07, rely=0.55, relwidth=0.86)

        # Password
        password_lbl = Label(frame, text="Password", font=("Product Sans", 12, "bold"), bg="#CDEBF6", fg="#000000")
        password_lbl.place(relx=0.07, rely=0.65)
        self.txtpass = ttk.Entry(frame, font=("Product Sans", 12), show="*")
        self.txtpass.place(relx=0.07, rely=0.70, relwidth=0.86)

        # ************* Buttons *************
        register_btn = Button(
            frame, text="Register", font=("Product Sans", 15, "bold"),
            bg="#006080", fg="white", cursor="hand2", relief=FLAT,
            command=self.register_user
        )
        register_btn.place(relx=0.07, rely=0.80, relwidth=0.86, relheight=0.08)

        btn_back = Button(
            frame, text="← Back to Login", font=("Product Sans", 10, "bold"),
            bg="#CDEBF6", fg="#000000", borderwidth=0, cursor="hand2",
            command=self.go_back
        )
        btn_back.place(relx=0.38, rely=0.91)

    # ************* Function: Register *************
    def register_user(self):
        fname = self.txt_fname.get()
        lname = self.txt_lname.get()
        username = self.txtuser.get()
        password = self.txtpass.get()

        if fname == "" or username == "" or password == "":
            messagebox.showerror("Error", "First Name, Username, and Password are required", parent=self.root)
            return

        try:
            # Connect to MySQL
            conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="Krutika#2004",
                database="management"
            )
            cursor = conn.cursor()

            # Insert user data
            cursor.execute("""
                INSERT INTO user (first_name, last_name, username, password)
                VALUES (%s, %s, %s, %s)
            """, (fname, lname, username, password))

            conn.commit()
            conn.close()

            messagebox.showinfo("Success", "Registered Successfully!", parent=self.root)

            # Clear fields
            self.txt_fname.delete(0, END)
            self.txt_lname.delete(0, END)
            self.txtuser.delete(0, END)
            self.txtpass.delete(0, END)

        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"Error: {err}", parent=self.root)


    # ************* Function: Go Back to Login *************
    def go_back(self):
        self.root.destroy()
        import login
        login.open_login_window()


# ************* Start Function *************
if __name__ == "__main__":
    root = Tk()
    obj = register_window(root)
    root.mainloop()


def open_register_window():
    root = Tk()
    obj = register_window(root)
    root.mainloop()
