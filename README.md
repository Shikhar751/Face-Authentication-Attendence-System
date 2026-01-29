# Face Authentication Attendance System

A comprehensive face recognition-based attendance management system with a modern GUI interface.

## Features

- **User Registration**: Register new users with face recognition
- **Face Recognition**: Real-time face detection and recognition for attendance marking
- **Attendance Tracking**: Mark time in/time out with automatic face recognition
- **Attendance Records**: View attendance records by date
- **User Management**: View and manage registered users
- **Statistics Dashboard**: View system statistics including total users and today's attendance

## Requirements

- Python 3.7 or higher
- Webcam/Camera
- Required Python packages (see requirements.txt)

## Installation

1. Install Python dependencies:
```bash
pip install -r requirements.txt
```

Note: This project uses OpenCV's built-in face detection and recognition (no dlib required). The system uses histogram-based face matching which works well for attendance systems.

2. Ensure you have a webcam connected to your system.

## Usage

Run the application:
```bash
python main.py
```

Or directly:
```bash
python gui_application.py
```

## How to Use

### Register a New User
1. Click "Register New User" from the main menu
2. Fill in the user details (Name and Employee ID are required)
3. Click "Capture Image" to take a photo using your webcam
4. Click "Register" to save the user

### Mark Attendance
1. Click "Mark Attendance" from the main menu
2. Position your face in front of the camera
3. The system will automatically recognize your face
4. Click "Mark Attendance" to record your attendance
5. The system will mark time in on first click, time out on second click

### View Attendance Records
1. Click "View Attendance Records" from the main menu
2. Select a date (defaults to today)
3. Click "Load" to view attendance records for that date

### Manage Users
1. Click "Manage Users" from the main menu
2. View all registered users
3. Select a user and click "Delete Selected" to remove them

## Project Structure

```
Face Authentication Attendance System/
├── main.py                      # Main entry point
├── gui_application.py           # GUI application
├── face_recognition_module.py   # Face recognition functionality
├── database_module.py           # Database operations
├── requirements.txt             # Python dependencies
├── README.md                    # This file
├── attendance_system.db         # SQLite database (created automatically)
├── face_encodings.pkl          # Face encodings storage (created automatically)
└── images/                      # User images directory (created automatically)
```

## Database Schema

### Users Table
- id (Primary Key)
- name
- employee_id (Unique)
- email
- phone
- department
- position
- registered_date
- image_path

### Attendance Table
- id (Primary Key)
- employee_id (Foreign Key)
- name
- date
- time_in
- time_out
- status

## Technical Details

- **Face Recognition**: Uses OpenCV's Haar Cascade for face detection and histogram-based feature matching for recognition
- **Database**: SQLite for data persistence
- **GUI Framework**: Tkinter (Python's built-in GUI library)
- **Computer Vision**: OpenCV for image processing and face detection

## Troubleshooting

1. **Camera not opening**: Ensure your webcam is connected and not being used by another application
2. **Face not recognized**: Ensure good lighting and face is clearly visible. Try capturing multiple images during registration
3. **Installation issues**: Make sure all dependencies are installed correctly: `pip install opencv-python numpy Pillow`
4. **Database errors**: If you encounter database I/O errors, delete the `attendance_system.db` file and restart the application

## License

This project is created for educational purposes.
