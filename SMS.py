import tkinter as tk
from tkinter import ttk, messagebox, simpledialog, filedialog
import sqlite3
import base64
import os


class StudentManagementSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Management System")
        self.root.geometry("1200x700")
        self.root.configure(bg="#f0f0f0")

        # Database setup
        self.conn = sqlite3.connect('student_management.db')
        self.c = self.conn.cursor()
        self.create_table()

        # Logo setup
        self.logo_path = None
        self.logo_img = None

        # Password protection
        self.password = "admin123"  # Default password
        self.authenticated = False
        self.check_password()

        # Only proceed if authenticated
        if self.authenticated:
            self.setup_gui()

    def create_table(self):
        self.c.execute('''CREATE TABLE IF NOT EXISTS students
                          (
                              id
                              INTEGER
                              PRIMARY
                              KEY,
                              name
                              TEXT
                              NOT
                              NULL,
                              course
                              TEXT
                              NOT
                              NULL,
                              mode
                              TEXT
                              NOT
                              NULL,
                              instructor
                              TEXT
                              NOT
                              NULL,
                              duration
                              TEXT
                              NOT
                              NULL,
                              fee
                              REAL
                              NOT
                              NULL,
                              time
                              TEXT
                              NOT
                              NULL
                          )''')
        self.conn.commit()

    def check_password(self):
        # Simple password protection
        password = simpledialog.askstring("Password", "Enter password:", show='*')
        if password == self.password:
            self.authenticated = True
        else:
            messagebox.showerror("Error", "Incorrect password")
            self.root.destroy()

    def add_logo(self):
        file_path = filedialog.askopenfilename(
            title="Select Logo",
            filetypes=[("Image files", "*.png;*.jpg;*.jpeg;*.gif;*.bmp"), ("All files", "*.*")]
        )

        if file_path:
            try:
                # Try to use PIL if available
                try:
                    from PIL import Image, ImageTk
                    img = Image.open(file_path)
                    img = img.resize((80, 80), Image.LANCZOS)
                    self.logo_img = ImageTk.PhotoImage(img)
                    self.logo_path = file_path

                    # Update logo label
                    self.logo_label.config(image=self.logo_img)
                    messagebox.showinfo("Success", "Logo added successfully!")

                except ImportError:
                    # Fallback to base64 encoding for basic image support
                    with open(file_path, "rb") as img_file:
                        img_data = base64.b64encode(img_file.read()).decode('utf-8')

                    # Store the image data
                    self.logo_path = file_path
                    self.logo_data = img_data

                    # Create a simple text representation
                    self.logo_label.config(text="[LOGO]", font=("Arial", 10, "bold"))
                    messagebox.showinfo("Success", "Logo reference added! Install PIL for better image support.")

            except Exception as e:
                messagebox.showerror("Error", f"Failed to load image: {str(e)}")

    def setup_gui(self):
        # Header frame with logo and title
        header_frame = tk.Frame(self.root, bg="#2c3e50", height=100)
        header_frame.pack(fill=tk.X, pady=(0, 10))
        header_frame.pack_propagate(False)

        # Logo section
        logo_container = tk.Frame(header_frame, bg="#2c3e50")
        logo_container.pack(side=tk.LEFT, padx=20)

        self.logo_label = tk.Label(logo_container, text="[LOGO]", font=("Arial", 10),
                                   fg="white", bg="#2c3e50", cursor="hand2")
        self.logo_label.pack(pady=10)
        self.logo_label.bind("<Button-1>", lambda e: self.add_logo())

        # Add logo hint
        logo_hint = tk.Label(logo_container, text="Click to add logo", font=("Arial", 8),
                             fg="lightgray", bg="#2c3e50")
        logo_hint.pack()

        title_label = tk.Label(header_frame, text="Student Management System",
                               font=("Arial", 24, "bold"), fg="white", bg="#2c3e50")
        title_label.pack(side=tk.LEFT, padx=20, pady=30)

        developer_label = tk.Label(header_frame, text="Developed by Waqas Javed",
                                   font=("Arial", 10), fg="white", bg="#2c3e50")
        developer_label.pack(side=tk.RIGHT, padx=20, pady=10)

        # Main content frame
        main_frame = tk.Frame(self.root, bg="#f0f0f0")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

        # Input frame
        input_frame = tk.LabelFrame(main_frame, text="Student Information",
                                    font=("Arial", 12, "bold"), bg="#f0f0f0")
        input_frame.pack(fill=tk.X, pady=(0, 10))

        # Form fields
        fields = [
            ("ID", "id_entry"),
            ("Student Name", "name_entry"),
            ("Course", "course_entry"),
            ("Mode (Online/Onsite)", "mode_combobox"),
            ("Instructor Name", "instructor_entry"),
            ("Duration of Course", "duration_entry"),
            ("Fee", "fee_entry"),
            ("Time of Class", "time_entry")
        ]

        self.entries = {}
        for i, (label, key) in enumerate(fields):
            row = i // 2
            col = (i % 2) * 2
            lbl = tk.Label(input_frame, text=label, bg="#f0f0f0")
            lbl.grid(row=row, column=col, padx=10, pady=5, sticky=tk.E)

            if key == "mode_combobox":
                entry = ttk.Combobox(input_frame, values=["Online", "Onsite"], state="readonly")
                entry.set("Online")
            else:
                entry = tk.Entry(input_frame)

            entry.grid(row=row, column=col + 1, padx=10, pady=5, sticky=tk.W + tk.E)
            self.entries[key] = entry

        # Button frame
        button_frame = tk.Frame(main_frame, bg="#f0f0f0")
        button_frame.pack(fill=tk.X, pady=10)

        buttons = [
            ("Add Student", self.add_student, "#27ae60"),
            ("Edit Student", self.edit_student, "#f39c12"),
            ("Delete Student", self.delete_student, "#e74c3c"),
            ("Clear Fields", self.clear_fields, "#95a5a6"),
            ("Change Password", self.change_password, "#3498db"),
            ("Add Logo", self.add_logo, "#9b59b6")
        ]

        for text, command, color in buttons:
            btn = tk.Button(button_frame, text=text, command=command,
                            bg=color, fg="white", font=("Arial", 10, "bold"))
            btn.pack(side=tk.LEFT, padx=5)

        # Search frame
        search_frame = tk.Frame(main_frame, bg="#f0f0f0")
        search_frame.pack(fill=tk.X, pady=5)

        tk.Label(search_frame, text="Search:", bg="#f0f0f0").pack(side=tk.LEFT, padx=5)
        self.search_entry = tk.Entry(search_frame, width=30)
        self.search_entry.pack(side=tk.LEFT, padx=5)
        self.search_entry.bind("<KeyRelease>", self.search_students)

        tk.Button(search_frame, text="Search", command=self.search_students,
                  bg="#2c3e50", fg="white").pack(side=tk.LEFT, padx=5)
        tk.Button(search_frame, text="Show All", command=self.load_data,
                  bg="#2c3e50", fg="white").pack(side=tk.LEFT, padx=5)

        # Treeview frame
        tree_frame = tk.Frame(main_frame)
        tree_frame.pack(fill=tk.BOTH, expand=True)

        # Scrollbars
        v_scroll = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL)
        v_scroll.pack(side=tk.RIGHT, fill=tk.Y)

        h_scroll = ttk.Scrollbar(tree_frame, orient=tk.HORIZONTAL)
        h_scroll.pack(side=tk.BOTTOM, fill=tk.X)

        # Treeview
        columns = ("ID", "Name", "Course", "Mode", "Instructor", "Duration", "Fee", "Time")
        self.tree = ttk.Treeview(tree_frame, columns=columns,
                                 yscrollcommand=v_scroll.set, xscrollcommand=h_scroll.set,
                                 selectmode="browse")

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120, minwidth=100)

        self.tree.pack(fill=tk.BOTH, expand=True)

        v_scroll.config(command=self.tree.yview)
        h_scroll.config(command=self.tree.xview)

        # Bind treeview selection
        self.tree.bind('<<TreeviewSelect>>', self.on_tree_select)

        # Load data
        self.load_data()

    def load_data(self):
        # Clear existing data
        for item in self.tree.get_children():
            self.tree.delete(item)

        # Fetch data from database
        self.c.execute("SELECT * FROM students")
        rows = self.c.fetchall()

        # Insert data into treeview
        for row in rows:
            self.tree.insert("", tk.END, values=row)

    def search_students(self, event=None):
        # Clear existing data
        for item in self.tree.get_children():
            self.tree.delete(item)

        search_term = self.search_entry.get().strip()

        if not search_term:
            self.load_data()
            return

        # Search in database
        self.c.execute('''SELECT *
                          FROM students
                          WHERE id LIKE ?
                             OR name LIKE ?
                             OR course LIKE ?
                             OR mode LIKE ?
                             OR instructor LIKE ?
                             OR duration LIKE ?
                             OR time LIKE ?''',
                       (f'%{search_term}%', f'%{search_term}%', f'%{search_term}%',
                        f'%{search_term}%', f'%{search_term}%', f'%{search_term}%',
                        f'%{search_term}%'))

        rows = self.c.fetchall()

        # Insert data into treeview
        for row in rows:
            self.tree.insert("", tk.END, values=row)

    def on_tree_select(self, event):
        selected = self.tree.focus()
        if selected:
            values = self.tree.item(selected, 'values')
            if values:
                self.entries['id_entry'].delete(0, tk.END)
                self.entries['id_entry'].insert(0, values[0])
                self.entries['name_entry'].delete(0, tk.END)
                self.entries['name_entry'].insert(0, values[1])
                self.entries['course_entry'].delete(0, tk.END)
                self.entries['course_entry'].insert(0, values[2])
                self.entries['mode_combobox'].set(values[3])
                self.entries['instructor_entry'].delete(0, tk.END)
                self.entries['instructor_entry'].insert(0, values[4])
                self.entries['duration_entry'].delete(0, tk.END)
                self.entries['duration_entry'].insert(0, values[5])
                self.entries['fee_entry'].delete(0, tk.END)
                self.entries['fee_entry'].insert(0, values[6])
                self.entries['time_entry'].delete(0, tk.END)
                self.entries['time_entry'].insert(0, values[7])

    def add_student(self):
        # Get values from entries
        data = self.get_form_data()
        if not data:
            return

        # Insert into database
        try:
            self.c.execute('''INSERT INTO students
                                  (name, course, mode, instructor, duration, fee, time)
                              VALUES (?, ?, ?, ?, ?, ?, ?)''',
                           (data['name'], data['course'], data['mode'],
                            data['instructor'], data['duration'], data['fee'], data['time']))
            self.conn.commit()
            self.load_data()
            self.clear_fields()
            messagebox.showinfo("Success", "Student added successfully")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to add student: {str(e)}")

    def edit_student(self):
        # Get student ID
        student_id = self.entries['id_entry'].get()
        if not student_id:
            messagebox.showerror("Error", "Please select a student to edit")
            return

        # Get values from entries
        data = self.get_form_data()
        if not data:
            return

        # Update database
        try:
            self.c.execute('''UPDATE students
                              SET name=?,
                                  course=?,
                                  mode=?,
                                  instructor=?,
                                  duration=?,
                                  fee=?,
                                  time=?
                              WHERE id = ?''',
                           (data['name'], data['course'], data['mode'],
                            data['instructor'], data['duration'], data['fee'],
                            data['time'], student_id))
            self.conn.commit()
            self.load_data()
            messagebox.showinfo("Success", "Student updated successfully")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to update student: {str(e)}")

    def delete_student(self):
        # Get student ID
        student_id = self.entries['id_entry'].get()
        if not student_id:
            messagebox.showerror("Error", "Please select a student to delete")
            return

        # Confirm deletion
        if messagebox.askyesno("Confirm", "Are you sure you want to delete this student?"):
            try:
                self.c.execute("DELETE FROM students WHERE id=?", (student_id,))
                self.conn.commit()
                self.load_data()
                self.clear_fields()
                messagebox.showinfo("Success", "Student deleted successfully")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to delete student: {str(e)}")

    def get_form_data(self):
        # Validate and get data from form
        name = self.entries['name_entry'].get().strip()
        course = self.entries['course_entry'].get().strip()
        mode = self.entries['mode_combobox'].get().strip()
        instructor = self.entries['instructor_entry'].get().strip()
        duration = self.entries['duration_entry'].get().strip()
        fee = self.entries['fee_entry'].get().strip()
        time = self.entries['time_entry'].get().strip()

        if not all([name, course, mode, instructor, duration, fee, time]):
            messagebox.showerror("Error", "Please fill all fields")
            return None

        try:
            fee = float(fee)
        except ValueError:
            messagebox.showerror("Error", "Fee must be a number")
            return None

        return {
            'name': name,
            'course': course,
            'mode': mode,
            'instructor': instructor,
            'duration': duration,
            'fee': fee,
            'time': time
        }

    def clear_fields(self):
        for key, entry in self.entries.items():
            if key == 'mode_combobox':
                entry.set("Online")
            else:
                entry.delete(0, tk.END)

    def change_password(self):
        new_password = simpledialog.askstring("Change Password", "Enter new password:", show='*')
        if new_password:
            confirm_password = simpledialog.askstring("Confirm Password", "Confirm new password:", show='*')
            if new_password == confirm_password:
                self.password = new_password
                messagebox.showinfo("Success", "Password changed successfully")
            else:
                messagebox.showerror("Error", "Passwords do not match")


if __name__ == "__main__":
    root = tk.Tk()
    app = StudentManagementSystem(root)
    root.mainloop()