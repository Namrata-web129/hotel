from tkinter import*
from PIL import Image, ImageTk  # pip install pillow
from tkinter import ttk
from tkinter import messagebox
import random
import mysql.connector

class Cust_Win:
    def __init__(self, root):
        self.root = root
        self.root.title("Hospital Management System")
        self.root.geometry("1296x550+230+220")

        #==========variables=====
        self.var_ref=StringVar()
        x=random.randint(1000,9999)
        self.var_ref.set(str(x))

        
        self.var_cust_name=StringVar()
        self.var_mother=StringVar()
        self.var_gender=StringVar()
        self.var_post=StringVar()
        self.var_mobile=StringVar()
        self.var_email=StringVar()
        self.var_nationality=StringVar()
        self.var_address=StringVar()
        self.var_id_proof=StringVar()
        self.var_id_number=StringVar()
        
        



        lbl_title=Label(self.root,text="ADD CUSTOMER DETAILS",font=("times new roman",18,"bold"),bg="black",fg="gold",bd=4,relief=RIDGE)
        lbl_title.place(x=0,y=0,width=1295,height=50)


        img2 = Image.open(r"C:\Users\namra\OneDrive\Desktop\Hotel Management System\Images\Grandhotel.jpeg")
        img2 = img2.resize((100, 100), Image.Resampling.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)

        lblimg = Label(self.root, image=self.photoimg2, bd=0, relief=RIDGE)
        lblimg.place(x=5, y=2, width=100, height=100)

        #======labelFrame=====
        labelframeleft=LabelFrame(self.root,bd=2,relief=RIDGE,text="Customer Details",padx=2,font=("times new roman",12,"bold"))
        labelframeleft.place(x=5,y=50,width=425,height=490)

        #========label and entrys===========
        lbl_cust_ref=Label(labelframeleft,text="Customer Ref",font=("times new roman",12,"bold"),padx=2,pady=6)
        lbl_cust_ref.grid(row=0,column=0,sticky=W)


        entry_ref=ttk.Entry(labelframeleft,textvariable=self.var_ref,width=29,font=("times new roman",13,"bold"),state="readonly")
        entry_ref.grid(row=0,column=1)

        #cust name
        cname=Label(labelframeleft,font=('arial',12,"bold"),text="Customer Name:",padx=2,pady=6)
        cname.grid(row=1,column=0,sticky=W)
        txtcname=ttk.Entry(labelframeleft,textvariable=self.var_cust_name,font=("arial",13,"bold"),width=29)
        txtcname.grid(row=1,column=1)

        #mothername
        lblmname=Label(labelframeleft,font=('arial',12,"bold"),text="Mother Name:",padx=2,pady=6)
        lblmname.grid(row=2,column=0,sticky=W)
        txtmname=ttk.Entry(labelframeleft,textvariable=self.var_mother,font=("arial",13,"bold"),width=29)
        txtmname.grid(row=2,column=1)

        #gender combobox
        label_gender=Label(labelframeleft,font=('arial',12,"bold"),text="Gender:",padx=2,pady=6)
        label_gender.grid(row=3,column=0,sticky=W)
        combo_gender=ttk.Combobox(labelframeleft,textvariable=self.var_gender,font=('arial',12,"bold"),width=27,state="readonly")
        combo_gender["value"]=("Male","Female","Other")
        combo_gender.current(0)
        combo_gender.grid(row=3,column=1)



        #postcode
        lblPostCode=Label(labelframeleft,font=('arial',12,"bold"),text="PostCode:",padx=2,pady=6)
        lblPostCode.grid(row=4,column=0,sticky=W)
        txtPostCode=ttk.Entry(labelframeleft,textvariable=self.var_post,font=("arial",13,"bold"),width=29)
        txtPostCode.grid(row=4,column=1)

        #mobilenumber
        lblMobile=Label(labelframeleft,font=('arial',12,"bold"),text="Mobile:",padx=2,pady=6)
        lblMobile.grid(row=5,column=0,sticky=W)
        txtMobile=ttk.Entry(labelframeleft,textvariable=self.var_mobile,font=("arial",13,"bold"),width=29)
        txtMobile.grid(row=5,column=1)

        #email
        lblEmail=Label(labelframeleft,font=('arial',12,"bold"),text="Email",padx=2,pady=6)
        lblEmail.grid(row=6,column=0,sticky=W)
        txtEmail=ttk.Entry(labelframeleft,textvariable=self.var_email,font=("arial",13,"bold"),width=29)
        txtEmail.grid(row=6,column=1)

        #nationality
        lblNationality=Label(labelframeleft,font=('arial',12,"bold"),text="Nationality:",padx=2,pady=6)
        lblNationality.grid(row=7,column=0,sticky=W)
        combo_Nationality=ttk.Combobox(labelframeleft,textvariable=self.var_nationality,font=('arial',12,"bold"),width=27,state="readonly")
        combo_Nationality["value"]=("Indian","American","Britist")
        combo_Nationality.current(0)
        combo_Nationality.grid(row=7,column=1)

        #idproof type combobox
        lblIdProof=Label(labelframeleft,font=('arial',12,"bold"),text="Id Proof Type:",padx=2,pady=6)
        lblIdProof.grid(row=8,column=0,sticky=W)
        combo_id=ttk.Combobox(labelframeleft,textvariable=self.var_id_proof,font=('arial',12,"bold"),width=27,state="readonly")
        combo_id["value"]=("AdharCard","DrivingLicence","Passport")
        combo_id.current(0)
        combo_id.grid(row=8,column=1)
        
        #id number
        lblIdNumber=Label(labelframeleft,font=('arial',12,"bold"),text="Id Number:",padx=2,pady=6)
        lblIdNumber.grid(row=9,column=0,sticky=W)
        txtIdNumber=ttk.Entry(labelframeleft,textvariable=self.var_id_number,font=("arial",13,"bold"),width=29)
        txtIdNumber.grid(row=9,column=1)

        #address
        lblIdAddress=Label(labelframeleft,font=('arial',12,"bold"),text="Address:",padx=2,pady=6)
        lblIdAddress.grid(row=10,column=0,sticky=W)
        txtAddress=ttk.Entry(labelframeleft,textvariable=self.var_address,font=("arial",13,"bold"),width=29)
        txtAddress.grid(row=10,column=1)


        #=====btns===
        btn_frame=Frame(labelframeleft,bd=2,relief=RIDGE)
        btn_frame.place(x=0,y=400,width=412,height=40)

        btnAdd=Button(btn_frame,text="Add",command=self.add_data,font=('arial',12,"bold"),bg="black",fg="gold",width=9)
        btnAdd.grid(row=0,column=0,padx=1)


        btnUpdate=Button(btn_frame,text="Update",command=self.update,font=('arial',12,"bold"),bg="black",fg="gold",width=9)
        btnUpdate.grid(row=0,column=1,padx=1)

        btnDelete=Button(btn_frame,text="Delete",command=self.mDelete,font=('arial',12,"bold"),bg="black",fg="gold",width=9)
        btnDelete.grid(row=0,column=2,padx=1)

        btnReset=Button(btn_frame,text="Reset",command=self.reset,font=('arial',12,"bold"),bg="black",fg="gold",width=9)
        btnReset.grid(row=0,column=3,padx=1)

        #====tabel frame search system====
        Table_Frame=LabelFrame(self.root,bd=2,relief=RIDGE,text="View Details And Search Sysatem",padx=2,font=("times new roman",12,"bold"))
        Table_Frame.place(x=435,y=50,width=860,height=490)

        lblSearchBy=Label(Table_Frame,font=('arial',12,"bold"),text="Search By:",bg="red",fg="white")
        lblSearchBy.grid(row=0,column=0,sticky=W,padx=2)
        
        self.search_var=StringVar()
        combo_Search=ttk.Combobox(Table_Frame,textvariable=self.search_var,font=('arial',12,"bold"),width=24,state="readonly")
        combo_Search["value"]=("Mobile","Ref")
        combo_Search.current(0)
        combo_Search.grid(row=0,column=1,padx=2)
        
        self.txt_search=StringVar()
        txtSearch=ttk.Entry(Table_Frame,textvariable=self.txt_search,font=("arial",13,"bold"),width=24)
        txtSearch.grid(row=0,column=2,padx=2)

        btnSearch=Button(Table_Frame,text="Search",command=self.search,font=('arial',12,"bold"),bg="black",fg="gold",width=9)
        btnSearch.grid(row=0,column=3,padx=1)

        btnShowAll=Button(Table_Frame,text="Show All",command=self.fetch_data,font=('arial',12,"bold"),bg="black",fg="gold",width=9)
        btnShowAll.grid(row=0,column=4,padx=1)

        # Stats button: shows last 10 days totals and counts from Mumbai
        # keep button visually same size as Search/Show All
        btnStats=Button(Table_Frame,text="Stats",command=self.show_last_10_days_stats,font=('arial',12,"bold"),bg="black",fg="gold",width=9)
        btnStats.grid(row=0,column=5,padx=6)


        #===show data table====
        details_table=Frame(Table_Frame,bd=2,relief=RIDGE)
        details_table.place(x=0,y=50,width=860,height=350)

        scroll_x=ttk.Scrollbar(details_table,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(details_table,orient=VERTICAL)

        self.Cust_Details_Table=ttk.Treeview(details_table,column=("ref","name","mother",
                                            "gender","post","mobile","email","nationality","idproof","idnumber","address"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)
        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)

        scroll_x.config(command=self.Cust_Details_Table.xview)
        scroll_y.config(command=self.Cust_Details_Table.yview)

        self.Cust_Details_Table.heading("ref",text="Refer No")
        self.Cust_Details_Table.heading("name",text="Name")
        self.Cust_Details_Table.heading("mother",text="Mother Name")
        self.Cust_Details_Table.heading("gender",text="Gender")
        self.Cust_Details_Table.heading("post",text="PostCode")
        self.Cust_Details_Table.heading("mobile",text="Mobile")
        self.Cust_Details_Table.heading("email",text="Email")
        self.Cust_Details_Table.heading("nationality",text="Nationality")
        self.Cust_Details_Table.heading("idproof",text="Id Proof")
        self.Cust_Details_Table.heading("idnumber",text="Id Number")
        self.Cust_Details_Table.heading("address",text="Address")
        
        self.Cust_Details_Table["show"]="headings"

        self.Cust_Details_Table.column("ref",width=100)
        self.Cust_Details_Table.column("name",width=100)
        self.Cust_Details_Table.column("mother",width=100)
        self.Cust_Details_Table.column("gender",width=100)
        self.Cust_Details_Table.column("post",width=100)
        self.Cust_Details_Table.column("mobile",width=100)
        self.Cust_Details_Table.column("email",width=100)
        self.Cust_Details_Table.column("nationality",width=100)
        self.Cust_Details_Table.column("idproof",width=100)
        self.Cust_Details_Table.column("idnumber",width=100)
        self.Cust_Details_Table.column("address",width=100)
        
        self.Cust_Details_Table.pack(fill=BOTH,expand=1)
        self.Cust_Details_Table.bind("<ButtonRelease-1>",self.get_cuersor)
        self.fetch_data()
    def add_data(self):
        if self.var_mobile.get()=="" or self.var_mother.get()=="":
            messagebox.showerror("Error","All fields are required",parent=self.root)
        else:
            try:
                conn = mysql.connector.connect(host="localhost",username="root",password="Krutika#2004",database="management")
                my_cursor = conn.cursor()
                # explicit column list so adding a CheckIn column later won't break inserts
                my_cursor.execute(
                    "INSERT INTO customer (Ref, Name, Mother, Gender, PostCode, Mobile, Email, Nationality, Idproof, idnumber, Address) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",
                    (
                        self.var_ref.get(),
                        self.var_cust_name.get(),
                        self.var_mother.get(),
                        self.var_gender.get(),
                        self.var_post.get(),
                        self.var_mobile.get(),
                        self.var_email.get(),
                        self.var_nationality.get(),
                        self.var_id_proof.get(),
                        self.var_id_number.get(),
                        self.var_address.get(),
                    ),
                )
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success","customer has been added")
            except Exception as es:
                messagebox.showwarning("Warning",f"Some thing went wrong:{str(es)}",parent=self.root)
    def fetch_data(self):
        conn=mysql.connector.connect(host="localhost",username="root",password="Krutika#2004",database="management")
        my_cursor=conn.cursor()                              
        my_cursor.execute("select * from customer")
        rows=my_cursor.fetchall()
        if len(rows)!=0:
            self.Cust_Details_Table.delete(*self.Cust_Details_Table.get_children())
            for i in rows:
                self.Cust_Details_Table.insert("",END,values=i)
            conn.commit()
        conn.close()
    def get_cuersor(self,event=""):
       cursor_row=self.Cust_Details_Table.focus()
       content=self.Cust_Details_Table.item(cursor_row)
       row=content.get("values")

       # defensive: item may be empty or have fewer columns (avoid IndexError)
       if not row:
           return

       # if row is a string (unexpected), don't attempt indexing into characters
       if isinstance(row, str):
           return

       # set fields only if available in the selected row
       try:
           if len(row) > 0:
               self.var_ref.set(row[0])
           if len(row) > 1:
               self.var_cust_name.set(row[1])
           if len(row) > 2:
               self.var_mother.set(row[2])
           if len(row) > 3:
               self.var_gender.set(row[3])
           if len(row) > 4:
               self.var_post.set(row[4])
           if len(row) > 5:
               self.var_mobile.set(row[5])
           if len(row) > 6:
               self.var_email.set(row[6])
           if len(row) > 7:
               self.var_nationality.set(row[7])
           if len(row) > 8:
               self.var_id_proof.set(row[8])
           if len(row) > 9:
               self.var_id_number.set(row[9])
           if len(row) > 10:
               self.var_address.set(row[10])
       except Exception:
           # If any unexpected structure appears, bail out silently to avoid crashing the UI
           return
       
    def update(self):
        if self.var_mobile.get()=="":
            messagebox.showerror("Error","Plesae enter mobile number",parent=self.root)
        else:
            conn=mysql.connector.connect(host="localhost",username="root",password="Krutika#2004",database="management")
            my_cursor=conn.cursor()                              
            my_cursor.execute("update customer set Name=%s,Mother=%s,Gender=%s,PostCode=%s,Mobile=%s,Email=%s,Nationality=%s,Idproof=%s,idnumber=%s,Address=%s where Ref=%s",(
                                                                                                                                                                        
                                                                                                                                                                        self.var_cust_name.get(),
                                                                                                                                                                        self.var_mother.get(),
                                                                                                                                                                        self.var_gender.get(),
                                                                                                                                                                        self.var_post.get(),
                                                                                                                                                                        self.var_mobile.get(),
                                                                                                                                                                        self.var_email.get(),
                                                                                                                                                                        self.var_nationality.get(),
                                                                                                                                                                        self.var_id_proof.get(),
                                                                                                                                                                        self.var_id_number.get(),
                                                                                                                                                                        self.var_address.get(),
                                                                                                                                                                        self.var_ref.get()                       
                                                                                                                                                                    ))
            conn.commit()
            self.fetch_data()
            conn.close
            messagebox.showinfo("Update","Customer details has been updated successfully",parent=self.root)
    def mDelete(self):
        mDelete=messagebox.askyesno("Hotel Managaement System","Do you want delete this customer",parent=self.root)
        if mDelete>0:
            conn=mysql.connector.connect(host="localhost",username="root",password="Krutika#2004",database="management")
            my_cursor=conn.cursor() 
            query="delete from customer where Ref=%s"
            value=(self.var_ref.get(),)
            my_cursor.execute(query,value)
        else:
            if not mDelete:
                return
        conn.commit()
        self.fetch_data()
        conn.close() 

    def reset(self):
        #self.var_ref.set(""),
        self.var_cust_name.set(""),
        self.var_mother.set(""),
        #self.var_gender.set(""),
        self.var_post.set(""),
        self.var_mobile.set(""),
        self.var_email.set(""),
        #self.var_nationality.set(""),
        #self.var_id_proof.set(""),
        self.var_id_number.set(""),
        self.var_address.set("")

        
        x=random.randint(1000,9999)
        self.var_ref.set(str(x))


    def search(self):
        conn=mysql.connector.connect(host="localhost",username="root",password="Krutika#2004",database="management")
        my_cursor=conn.cursor() 

        my_cursor.execute("select * from customer where "+str(self.search_var.get())+" LIKE '%"+str(self.txt_search.get())+"%'")
        rows=my_cursor.fetchall()
        if len (rows)!=0:
            self.Cust_Details_Table.delete(*self.Cust_Details_Table.get_children()) 
            for i in rows:
                self.Cust_Details_Table.insert("",END,values=i)
            conn.commit()
        conn.close()

    def show_last_10_days_stats(self):
        """Show visitor stats from room booking table (last 10 days).
        Uses room.check_in date and joins with customer for city info from Address.
        """
        import datetime
        try:
            conn = mysql.connector.connect(host="localhost",username="root",password="Krutika#2004",database="management")
            cur = conn.cursor(buffered=True)
        except Exception as e:
            messagebox.showerror("DB Error", f"Could not connect to database:\n{e}", parent=self.root)
            return

        try:
            # Compute parsed-date expression used across queries (handles dd/mm/YYYY, dd-mm-YYYY, YYYY-mm-dd or native DATE)
            parsed_expr = "DATE(COALESCE(STR_TO_DATE(r.check_in, '%d/%m/%Y'), STR_TO_DATE(r.check_in, '%d-%m-%Y'), STR_TO_DATE(r.check_in, '%Y-%m-%d'), r.check_in))"

            # Determine reference latest check-in date from data (so "last 10 days" is relative to that latest booking)
            q_latest = f"SELECT MAX({parsed_expr}) FROM room r"
            cur.execute(q_latest)
            latest_row = cur.fetchone()
            latest_date = latest_row[0] if latest_row and latest_row[0] is not None else None
            if latest_date is None:
                # Fall back to today if no parsed dates present
                latest_date = datetime.date.today()

            # Window: last 10 days relative to latest_date (inclusive)
            window_days = 10
            window_start = latest_date - datetime.timedelta(days=window_days - 1)

            # Total distinct customers for window_start .. latest_date
            q_total = f"SELECT COUNT(DISTINCT r.contact) FROM room r WHERE {parsed_expr} >= %s AND {parsed_expr} <= %s"
            cur.execute(q_total, (window_start, latest_date))
            total_row = cur.fetchone()
            total_count = total_row[0] if total_row and total_row[0] is not None else 0

            # City breakdown for that same window
            q_city = (
                f"SELECT {parsed_expr} AS visit_date, LOWER(TRIM(COALESCE(SUBSTRING_INDEX(c.Address, ',', -1), ''))) AS city, COUNT(DISTINCT r.contact) AS cnt "
                f"FROM room r LEFT JOIN customer c ON r.contact = c.Mobile "
                f"WHERE {parsed_expr} >= %s AND {parsed_expr} <= %s "
                f"GROUP BY {parsed_expr}, LOWER(TRIM(COALESCE(SUBSTRING_INDEX(c.Address, ',', -1), ''))) "
                f"ORDER BY visit_date DESC, cnt DESC"
            )
            cur.execute(q_city, (window_start, latest_date))
            rows_city = cur.fetchall()

            # Diagnostic query to show parsed check_in values (useful when last-10-days returns no rows)
            q_diag = (
                "SELECT r.contact, r.check_in, "
                "DATE(COALESCE(STR_TO_DATE(r.check_in, '%d/%m/%Y'), "
                "STR_TO_DATE(r.check_in, '%d-%m-%Y'), STR_TO_DATE(r.check_in, '%Y-%m-%d'), r.check_in)) "
                "AS parsed_date, LOWER(TRIM(COALESCE(SUBSTRING_INDEX(c.Address, ',', -1), ''))) AS city "
                "FROM room r LEFT JOIN customer c ON r.contact = c.Mobile "
                "ORDER BY parsed_date DESC LIMIT 20"
            )

            # Show results in Toplevel window
            win = Toplevel(self.root)
            win.title("Last 10 Days - Customer Visit Stats (from Room Bookings)")
            win.geometry("700x420+350+180")

            # Summary frame
            lbl_summary = Label(win, text=f"Total Customers Visited (Last 10 Days): {total_count}", 
                               font=("arial", 13, "bold"), bg="lightblue", fg="black")
            lbl_summary.pack(fill=X, padx=8, pady=8)

            # Treeview frame
            frame_table = Frame(win)
            frame_table.pack(fill=BOTH, expand=1, padx=8, pady=8)

            tree = ttk.Treeview(frame_table, columns=("date", "city", "count"), show="headings", height=18)
            tree.heading("date", text="Visit Date")
            tree.heading("city", text="City")
            tree.heading("count", text="Customer Count")
            tree.column("date", width=120, anchor=CENTER)
            tree.column("city", width=280)
            tree.column("count", width=100, anchor=CENTER)

            vsb = ttk.Scrollbar(frame_table, orient=VERTICAL, command=tree.yview)
            tree.configure(yscrollcommand=vsb.set)
            tree.grid(row=0, column=0, sticky=NSEW)
            vsb.grid(row=0, column=1, sticky=NS)
            frame_table.grid_rowconfigure(0, weight=1)
            frame_table.grid_columnconfigure(0, weight=1)

            if rows_city:
                for date_val, city, cnt in rows_city:
                    date_str = date_val.isoformat() if hasattr(date_val, "isoformat") else str(date_val)
                    city_name = city if city and city.strip() != '' else '(unknown)'
                    tree.insert("", END, values=(date_str, city_name, cnt))
            else:
                # No bookings in the last 10 days. Show diagnostic parsed dates so you can verify parsing.
                cur.execute(q_diag)
                diag_rows = cur.fetchall()
                if diag_rows:
                    # Replace the placeholder with parsed recent rows: (parsed_date, original check_in, contact)
                    # We'll show parsed_date in Visit Date, original string in City column (for quick inspection), and contact in count column.
                    tree.delete(*tree.get_children())
                    for contact, orig_check, parsed_date in diag_rows:
                        parsed_str = parsed_date.isoformat() if hasattr(parsed_date, 'isoformat') and parsed_date is not None else str(parsed_date)
                        tree.insert("", END, values=(parsed_str, str(orig_check), str(contact)))
                    lbl_summary.config(text=f"Total Customers Visited (Last 10 Days): {total_count}  (no recent bookings; showing recent parsed check_in values)")
                else:
                    tree.insert("", END, values=("—", "No data", 0))

        except Exception as e:
            messagebox.showerror("Query Error", f"Error while computing stats:\n{e}", parent=self.root)
        finally:
            try:
                cur.close()
            except Exception:
                pass
            conn.close()








        







if __name__=="__main__":
     root=Tk()
     obj=Cust_Win(root)
     root.mainloop()