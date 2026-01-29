"""
GUI Application for Face Authentication Attendance System
"""
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import cv2
from PIL import Image, ImageTk
import os
from datetime import datetime
from face_recognition_module import FaceRecognitionSystem
from database_module import Database


class AttendanceGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Face Authentication Attendance System")
        self.root.geometry("1200x700")
        self.root.configure(bg='#f0f0f0')
        
        # Initialize modules
        self.face_system = FaceRecognitionSystem()
        self.database = Database()
        
        # Create images directory if it doesn't exist
        if not os.path.exists('images'):
            os.makedirs('images')
        
        self.setup_main_window()
    
    def setup_main_window(self):
        """Setup the main window"""
        # Header
        header_frame = tk.Frame(self.root, bg='#2c3e50', height=80)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(
            header_frame,
            text="Face Authentication Attendance System",
            font=('Arial', 24, 'bold'),
            bg='#2c3e50',
            fg='white'
        )
        title_label.pack(pady=20)
        
        # Main content frame
        main_frame = tk.Frame(self.root, bg='#f0f0f0', padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Statistics frame
        stats_frame = tk.Frame(main_frame, bg='white', relief=tk.RAISED, bd=2)
        stats_frame.pack(fill=tk.X, pady=(0, 20))
        
        stats = self.database.get_statistics()
        
        stats_label = tk.Label(
            stats_frame,
            text="Statistics",
            font=('Arial', 16, 'bold'),
            bg='white'
        )
        stats_label.pack(pady=10)
        
        stats_content = tk.Frame(stats_frame, bg='white')
        stats_content.pack(pady=10)
        
        # Store label references for updating
        self.stats_labels = {}
        
        self.stats_labels['total_users'] = tk.Label(
            stats_content,
            text=f"Total Users: {stats['total_users']}",
            font=('Arial', 12),
            bg='white'
        )
        self.stats_labels['total_users'].pack(side=tk.LEFT, padx=30)
        
        self.stats_labels['new_users_today'] = tk.Label(
            stats_content,
            text=f"New Users Today: {stats['new_users_today']}",
            font=('Arial', 12),
            bg='white'
        )
        self.stats_labels['new_users_today'].pack(side=tk.LEFT, padx=30)
        
        self.stats_labels['today_attendance'] = tk.Label(
            stats_content,
            text=f"Today's Attendance: {stats['today_attendance']}",
            font=('Arial', 12),
            bg='white'
        )
        self.stats_labels['today_attendance'].pack(side=tk.LEFT, padx=30)
        
        self.stats_labels['present_today'] = tk.Label(
            stats_content,
            text=f"Present Today: {stats['present_today']}",
            font=('Arial', 12),
            bg='white'
        )
        self.stats_labels['present_today'].pack(side=tk.LEFT, padx=30)
        
        # Buttons frame
        buttons_frame = tk.Frame(main_frame, bg='#f0f0f0')
        buttons_frame.pack(fill=tk.BOTH, expand=True)
        
        # Button style
        button_style = {
            'font': ('Arial', 14, 'bold'),
            'width': 25,
            'height': 3,
            'relief': tk.RAISED,
            'bd': 3,
            'cursor': 'hand2'
        }
        
        # Register New User button
        register_btn = tk.Button(
            buttons_frame,
            text="Register New User",
            bg='#3498db',
            fg='white',
            command=self.open_register_window,
            **button_style
        )
        register_btn.pack(pady=15)
        
        # Mark Attendance button
        attendance_btn = tk.Button(
            buttons_frame,
            text="Mark Attendance",
            bg='#2ecc71',
            fg='white',
            command=self.open_attendance_window,
            **button_style
        )
        attendance_btn.pack(pady=15)
        
        # View Attendance button
        view_btn = tk.Button(
            buttons_frame,
            text="View Attendance Records",
            bg='#9b59b6',
            fg='white',
            command=self.open_view_attendance_window,
            **button_style
        )
        view_btn.pack(pady=15)
        
        # Manage Users button
        manage_btn = tk.Button(
            buttons_frame,
            text="Manage Users",
            bg='#e74c3c',
            fg='white',
            command=self.open_manage_users_window,
            **button_style
        )
        manage_btn.pack(pady=15)
    
    def open_register_window(self):
        """Open registration window"""
        register_window = tk.Toplevel(self.root)
        register_window.title("Register New User")
        register_window.geometry("600x700")
        register_window.configure(bg='#f0f0f0')
        
        # Form fields
        tk.Label(register_window, text="Name:", font=('Arial', 12), bg='#f0f0f0').pack(pady=10)
        name_entry = tk.Entry(register_window, font=('Arial', 12), width=40)
        name_entry.pack()
        
        tk.Label(register_window, text="Employee ID:", font=('Arial', 12), bg='#f0f0f0').pack(pady=10)
        emp_id_entry = tk.Entry(register_window, font=('Arial', 12), width=40)
        emp_id_entry.pack()
        
        tk.Label(register_window, text="Email:", font=('Arial', 12), bg='#f0f0f0').pack(pady=10)
        email_entry = tk.Entry(register_window, font=('Arial', 12), width=40)
        email_entry.pack()
        
        tk.Label(register_window, text="Phone:", font=('Arial', 12), bg='#f0f0f0').pack(pady=10)
        phone_entry = tk.Entry(register_window, font=('Arial', 12), width=40)
        phone_entry.pack()
        
        tk.Label(register_window, text="Department:", font=('Arial', 12), bg='#f0f0f0').pack(pady=10)
        dept_entry = tk.Entry(register_window, font=('Arial', 12), width=40)
        dept_entry.pack()
        
        tk.Label(register_window, text="Position:", font=('Arial', 12), bg='#f0f0f0').pack(pady=10)
        position_entry = tk.Entry(register_window, font=('Arial', 12), width=40)
        position_entry.pack()
        
        image_path_var = tk.StringVar()
        captured_image_label = None
        
        def capture_image():
            """Capture a single image from webcam and validate face"""
            emp_id = emp_id_entry.get().strip()
            if not emp_id:
                messagebox.showwarning("Warning", "Please enter Employee ID first")
                return
            
            # Use face system's capture helper
            frame = self.face_system.capture_image()
            if frame is None:
                messagebox.showerror("Error", "Could not open camera or capture image")
                return
            
            # Detect faces in captured frame
            face_rects, _ = self.face_system.detect_faces(frame)
            if len(face_rects) == 0:
                messagebox.showwarning("Warning", "No face detected. Please try again with your face clearly visible.")
                return
            if len(face_rects) > 1:
                messagebox.showwarning("Warning", "Multiple faces detected. Please ensure only one person is in front of the camera.")
                return
            
            # Ensure images directory exists
            if not os.path.exists('images'):
                os.makedirs('images')
            
            image_path = f"images/{emp_id}.jpg"
            success = cv2.imwrite(image_path, frame)
            if not success or not os.path.exists(image_path):
                messagebox.showerror("Error", "Failed to save captured image")
                return
            
            image_path_var.set(image_path)
            
            # Show captured image in registration window
            nonlocal captured_image_label
            if captured_image_label:
                captured_image_label.destroy()
            
            display_frame = tk.Frame(register_window, bg='#f0f0f0')
            display_frame.pack(pady=10)
            
            captured_img = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            captured_img = Image.fromarray(captured_img)
            captured_img = captured_img.resize((200, 150))
            captured_imgtk = ImageTk.PhotoImage(image=captured_img)
            
            captured_image_label = tk.Label(
                display_frame,
                image=captured_imgtk,
                text="Captured Image",
                compound=tk.TOP,
                font=('Arial', 10),
                bg='#f0f0f0'
            )
            captured_image_label.image = captured_imgtk
            captured_image_label.pack()
            
            messagebox.showinfo("Success", "Image captured successfully! Now click 'Register' to save this user.")
        
        def register_user():
            """Register the user"""
            name = name_entry.get().strip()
            emp_id = emp_id_entry.get().strip()
            email = email_entry.get().strip()
            phone = phone_entry.get().strip()
            dept = dept_entry.get().strip()
            position = position_entry.get().strip()
            image_path = image_path_var.get()
            
            if not name or not emp_id:
                messagebox.showerror("Error", "Name and Employee ID are required")
                return
            
            if not image_path:
                messagebox.showerror("Error", "Please capture an image first")
                return
            
            # Verify image file exists
            if not os.path.exists(image_path):
                messagebox.showerror("Error", "Image file not found. Please capture image again.")
                return
            
            # Register face (use employee_id as identifier)
            if self.face_system.register_face(emp_id, image_path):
                # Add to database
                if self.database.add_user(name, emp_id, email, phone, dept, position, image_path):
                    # Ask if user wants to mark attendance
                    register_window.destroy()
                    self.refresh_main_window()
                    
                    response = messagebox.askyesno(
                        "Registration Successful", 
                        f"User {name} (ID: {emp_id}) registered successfully!\n\nWould you like to mark attendance now?",
                        icon='question'
                    )
                    
                    if response:
                        # Open attendance window
                        self.open_attendance_window()
                else:
                    messagebox.showerror("Error", "Employee ID already exists in database")
            else:
                messagebox.showerror(
                    "Error", 
                    "Failed to detect face in image.\n\nPlease ensure:\n"
                    "- Only one face is visible\n"
                    "- Face is clearly visible\n"
                    "- Good lighting\n"
                    "- Try capturing again"
                )
        
        # Buttons
        button_frame = tk.Frame(register_window, bg='#f0f0f0')
        button_frame.pack(pady=20)
        
        tk.Button(
            button_frame,
            text="Capture Image",
            command=capture_image,
            bg='#3498db',
            fg='white',
            font=('Arial', 12, 'bold'),
            width=15,
            height=2
        ).pack(side=tk.LEFT, padx=10)
        
        # Register button is always clickable; it will still validate that an image exists
        tk.Button(
            button_frame,
            text="Register",
            command=register_user,
            bg='#2ecc71',
            fg='white',
            font=('Arial', 12, 'bold'),
            width=15,
            height=2
        ).pack(side=tk.LEFT, padx=10)
        
        tk.Button(
            button_frame,
            text="Cancel",
            command=register_window.destroy,
            bg='#e74c3c',
            fg='white',
            font=('Arial', 12, 'bold'),
            width=15,
            height=2
        ).pack(side=tk.LEFT, padx=10)
    
    def open_attendance_window(self):
        """Open attendance marking window"""
        # Reload face encodings to include newly registered users
        self.face_system.load_encodings()
        
        attendance_window = tk.Toplevel(self.root)
        attendance_window.title("Mark Attendance")
        attendance_window.geometry("800x600")
        attendance_window.configure(bg='#f0f0f0')
        
        # Video frame
        video_frame = tk.Frame(attendance_window, bg='black', width=640, height=480)
        video_frame.pack(pady=20)
        video_frame.pack_propagate(False)
        
        video_label = tk.Label(video_frame, bg='black')
        video_label.pack()
        
        # Status label
        status_label = tk.Label(
            attendance_window,
            text="Position your face in front of the camera",
            font=('Arial', 14, 'bold'),
            bg='#f0f0f0',
            fg='#2c3e50'
        )
        status_label.pack(pady=10)
        
        recognized_name = tk.StringVar()
        recognized_name.set("")
        
        name_label = tk.Label(
            attendance_window,
            textvariable=recognized_name,
            font=('Arial', 16, 'bold'),
            bg='#f0f0f0',
            fg='#27ae60'
        )
        name_label.pack()
        
        def update_video():
            """Update video feed"""
            cap = cv2.VideoCapture(0)
            if not cap.isOpened():
                status_label.config(text="Could not open camera", fg='red')
                return
            
            ret, frame = cap.read()
            if ret:
                # Recognize faces
                recognized_faces = self.face_system.recognize_face(frame)
                
                # Draw rectangles and names
                for emp_id, (left, top, right, bottom) in recognized_faces:
                    # Get actual name from database for display
                    display_name = emp_id
                    user = self.database.get_user(emp_id)
                    if user:
                        display_name = user[1]  # user[1] is name
                    
                    cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)
                    cv2.putText(frame, display_name, (left, top - 10), 
                              cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)
                    
                    if emp_id != "Unknown":
                        recognized_name.set(f"Recognized: {emp_id}")
                        status_label.config(text=f"Face recognized: {display_name}!", fg='green')
                
                # Convert to PhotoImage
                frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                img = Image.fromarray(frame_rgb)
                img = img.resize((640, 480))
                imgtk = ImageTk.PhotoImage(image=img)
                
                video_label.imgtk = imgtk
                video_label.config(image=imgtk)
            
            cap.release()
            
            if attendance_window.winfo_exists():
                attendance_window.after(30, update_video)
        
        def mark_attendance():
            """Mark attendance for recognized person"""
            name_str = recognized_name.get()
            if not name_str or name_str == "":
                messagebox.showwarning("Warning", "No face recognized. Please position yourself in front of the camera.")
                return
            
            # Extract employee_id from "Recognized: employee_id"
            if "Recognized: " in name_str:
                emp_id = name_str.replace("Recognized: ", "")
            else:
                emp_id = name_str
            
            # Get user details from database
            user = self.database.get_user(emp_id)
            
            if user:
                name = user[1]  # user[1] is name
                # Check if already marked attendance today
                today = datetime.now().strftime('%Y-%m-%d')
                today_records = self.database.get_attendance_by_date(today)
                
                already_marked = False
                for record in today_records:
                    if record[1] == emp_id:  # record[1] is employee_id
                        if record[5]:  # record[5] is time_out
                            messagebox.showinfo("Info", f"{name} has already marked attendance for today (Time Out: {record[5]})")
                        else:
                            # Mark time out
                            self.database.mark_attendance(emp_id, name, time_out=True)
                            messagebox.showinfo("Success", f"Time Out marked for {name}")
                        already_marked = True
                        break
                
                if not already_marked:
                    # Mark time in
                    self.database.mark_attendance(emp_id, name, time_in=True)
                    messagebox.showinfo("Success", f"Attendance marked for {name}")
                    attendance_window.destroy()
            else:
                messagebox.showerror("Error", "User not found in database")
        
        # Buttons
        button_frame = tk.Frame(attendance_window, bg='#f0f0f0')
        button_frame.pack(pady=20)
        
        tk.Button(
            button_frame,
            text="Mark Attendance",
            command=mark_attendance,
            bg='#2ecc71',
            fg='white',
            font=('Arial', 12, 'bold'),
            width=20,
            height=2
        ).pack(side=tk.LEFT, padx=10)
        
        tk.Button(
            button_frame,
            text="Close",
            command=attendance_window.destroy,
            bg='#e74c3c',
            fg='white',
            font=('Arial', 12, 'bold'),
            width=20,
            height=2
        ).pack(side=tk.LEFT, padx=10)
        
        # Start video feed
        update_video()
    
    def open_view_attendance_window(self):
        """Open attendance viewing window"""
        view_window = tk.Toplevel(self.root)
        view_window.title("View Attendance Records")
        view_window.geometry("1000x600")
        view_window.configure(bg='#f0f0f0')
        
        # Date selection
        date_frame = tk.Frame(view_window, bg='#f0f0f0')
        date_frame.pack(pady=10)
        
        tk.Label(date_frame, text="Select Date:", font=('Arial', 12), bg='#f0f0f0').pack(side=tk.LEFT, padx=10)
        
        date_entry = tk.Entry(date_frame, font=('Arial', 12), width=15)
        date_entry.insert(0, datetime.now().strftime('%Y-%m-%d'))
        date_entry.pack(side=tk.LEFT, padx=10)
        
        def load_attendance():
            """Load attendance records"""
            date = date_entry.get().strip()
            if not date:
                messagebox.showerror("Error", "Please enter a date")
                return
            
            records = self.database.get_attendance_by_date(date)
            
            # Clear treeview
            for item in tree.get_children():
                tree.delete(item)
            
            # Add records
            for record in records:
                tree.insert('', 'end', values=(
                    record[1],  # employee_id
                    record[2],  # name
                    record[3],  # date
                    record[4] if record[4] else 'N/A',  # time_in
                    record[5] if record[5] else 'N/A',  # time_out
                    record[6]   # status
                ))
        
        tk.Button(
            date_frame,
            text="Load",
            command=load_attendance,
            bg='#3498db',
            fg='white',
            font=('Arial', 12),
            width=10
        ).pack(side=tk.LEFT, padx=10)
        
        # Treeview for records
        tree_frame = tk.Frame(view_window, bg='#f0f0f0')
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        scrollbar = tk.Scrollbar(tree_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        tree = ttk.Treeview(
            tree_frame,
            columns=('Employee ID', 'Name', 'Date', 'Time In', 'Time Out', 'Status'),
            show='headings',
            yscrollcommand=scrollbar.set
        )
        
        tree.heading('Employee ID', text='Employee ID')
        tree.heading('Name', text='Name')
        tree.heading('Date', text='Date')
        tree.heading('Time In', text='Time In')
        tree.heading('Time Out', text='Time Out')
        tree.heading('Status', text='Status')
        
        tree.column('Employee ID', width=120)
        tree.column('Name', width=150)
        tree.column('Date', width=120)
        tree.column('Time In', width=100)
        tree.column('Time Out', width=100)
        tree.column('Status', width=100)
        
        tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=tree.yview)
        
        # Load today's attendance by default
        load_attendance()
    
    def open_manage_users_window(self):
        """Open user management window"""
        manage_window = tk.Toplevel(self.root)
        manage_window.title("Manage Users")
        manage_window.geometry("1000x500")
        manage_window.configure(bg='#f0f0f0')
        
        # Treeview for users
        tree_frame = tk.Frame(manage_window, bg='#f0f0f0')
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        scrollbar = tk.Scrollbar(tree_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        tree = ttk.Treeview(
            tree_frame,
            columns=('ID', 'Name', 'Employee ID', 'Email', 'Phone', 'Department', 'Position'),
            show='headings',
            yscrollcommand=scrollbar.set
        )
        
        tree.heading('ID', text='ID')
        tree.heading('Name', text='Name')
        tree.heading('Employee ID', text='Employee ID')
        tree.heading('Email', text='Email')
        tree.heading('Phone', text='Phone')
        tree.heading('Department', text='Department')
        tree.heading('Position', text='Position')
        
        tree.column('ID', width=50)
        tree.column('Name', width=150)
        tree.column('Employee ID', width=120)
        tree.column('Email', width=150)
        tree.column('Phone', width=120)
        tree.column('Department', width=120)
        tree.column('Position', width=120)
        
        tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=tree.yview)
        
        def load_users():
            """Load users into treeview"""
            for item in tree.get_children():
                tree.delete(item)
            
            users = self.database.get_all_users()
            for user in users:
                tree.insert('', 'end', values=user[:7])
        
        def delete_user():
            """Delete selected user"""
            selected = tree.selection()
            if not selected:
                messagebox.showwarning("Warning", "Please select a user to delete")
                return
            
            item = tree.item(selected[0])
            emp_id = item['values'][2]  # Employee ID
            
            if messagebox.askyesno("Confirm", f"Delete user {item['values'][1]}?"):
                if self.database.delete_user(emp_id):
                    # Remove from face recognition system
                    try:
                        if emp_id in self.face_system.known_faces:
                            del self.face_system.known_faces[emp_id]
                            self.face_system.save_encodings()
                    except Exception as e:
                        print(f"Error removing face: {e}")
                    
                    messagebox.showinfo("Success", "User deleted successfully")
                    load_users()
                else:
                    messagebox.showerror("Error", "Failed to delete user")
        
        # Buttons
        button_frame = tk.Frame(manage_window, bg='#f0f0f0')
        button_frame.pack(pady=10)
        
        tk.Button(
            button_frame,
            text="Refresh",
            command=load_users,
            bg='#3498db',
            fg='white',
            font=('Arial', 12),
            width=15
        ).pack(side=tk.LEFT, padx=10)
        
        tk.Button(
            button_frame,
            text="Delete Selected",
            command=delete_user,
            bg='#e74c3c',
            fg='white',
            font=('Arial', 12),
            width=15
        ).pack(side=tk.LEFT, padx=10)
        
        # Load users
        load_users()
    
    def refresh_main_window(self):
        """Refresh main window statistics"""
        if hasattr(self, 'stats_labels'):
            stats = self.database.get_statistics()
            self.stats_labels['total_users'].config(text=f"Total Users: {stats['total_users']}")
            self.stats_labels['new_users_today'].config(text=f"New Users Today: {stats['new_users_today']}")
            self.stats_labels['today_attendance'].config(text=f"Today's Attendance: {stats['today_attendance']}")
            self.stats_labels['present_today'].config(text=f"Present Today: {stats['present_today']}")


def main():
    root = tk.Tk()
    app = AttendanceGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
