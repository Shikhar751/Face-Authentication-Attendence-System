"""
Database Module
Handles all database operations for users and attendance
"""
import sqlite3
import os
from datetime import datetime


class Database:
    def __init__(self, db_name='attendance_system.db'):
        self.db_name = db_name
        self.init_database()
    
    def get_connection(self):
        """Get database connection"""
        return sqlite3.connect(self.db_name)
    
    def init_database(self):
        """Initialize database tables"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Users table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                employee_id TEXT UNIQUE NOT NULL,
                email TEXT,
                phone TEXT,
                department TEXT,
                position TEXT,
                registered_date TEXT,
                image_path TEXT
            )
        ''')
        
        # Attendance table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS attendance (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                employee_id TEXT NOT NULL,
                name TEXT NOT NULL,
                date TEXT NOT NULL,
                time_in TEXT,
                time_out TEXT,
                status TEXT,
                FOREIGN KEY (employee_id) REFERENCES users(employee_id)
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def add_user(self, name, employee_id, email='', phone='', department='', position='', image_path=''):
        """Add a new user to the database"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            registered_date = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            cursor.execute('''
                INSERT INTO users (name, employee_id, email, phone, department, position, registered_date, image_path)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (name, employee_id, email, phone, department, position, registered_date, image_path))
            
            conn.commit()
            conn.close()
            return True
        except sqlite3.IntegrityError:
            conn.close()
            return False
    
    def get_user(self, employee_id):
        """Get user by employee ID"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM users WHERE employee_id = ?', (employee_id,))
        user = cursor.fetchone()
        
        conn.close()
        return user
    
    def get_all_users(self):
        """Get all users"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM users ORDER BY name')
        users = cursor.fetchall()
        
        conn.close()
        return users
    
    def delete_user(self, employee_id):
        """Delete a user"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('DELETE FROM users WHERE employee_id = ?', (employee_id,))
        conn.commit()
        
        deleted = cursor.rowcount > 0
        conn.close()
        return deleted
    
    def mark_attendance(self, employee_id, name, time_in=None, time_out=None, status='Present'):
        """Mark attendance for a user"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        date = datetime.now().strftime('%Y-%m-%d')
        current_time = datetime.now().strftime('%H:%M:%S')
        
        # Check if attendance already exists for today
        cursor.execute('''
            SELECT * FROM attendance 
            WHERE employee_id = ? AND date = ?
        ''', (employee_id, date))
        
        existing = cursor.fetchone()
        
        if existing:
            # Update existing record
            if time_out:
                cursor.execute('''
                    UPDATE attendance 
                    SET time_out = ?, status = ?
                    WHERE employee_id = ? AND date = ?
                ''', (current_time, status, employee_id, date))
            else:
                cursor.execute('''
                    UPDATE attendance 
                    SET time_in = ?, status = ?
                    WHERE employee_id = ? AND date = ?
                ''', (current_time, status, employee_id, date))
        else:
            # Create new record
            cursor.execute('''
                INSERT INTO attendance (employee_id, name, date, time_in, time_out, status)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (employee_id, name, date, current_time if time_in else None, 
                  current_time if time_out else None, status))
        
        conn.commit()
        conn.close()
        return True
    
    def get_attendance_by_date(self, date):
        """Get attendance records for a specific date"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT * FROM attendance 
            WHERE date = ? 
            ORDER BY time_in
        ''', (date,))
        
        records = cursor.fetchall()
        conn.close()
        return records
    
    def get_attendance_by_employee(self, employee_id, start_date=None, end_date=None):
        """Get attendance records for a specific employee"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        if start_date and end_date:
            cursor.execute('''
                SELECT * FROM attendance 
                WHERE employee_id = ? AND date BETWEEN ? AND ?
                ORDER BY date DESC
            ''', (employee_id, start_date, end_date))
        else:
            cursor.execute('''
                SELECT * FROM attendance 
                WHERE employee_id = ?
                ORDER BY date DESC
            ''', (employee_id,))
        
        records = cursor.fetchall()
        conn.close()
        return records
    
    def get_today_attendance(self):
        """Get today's attendance records"""
        today = datetime.now().strftime('%Y-%m-%d')
        return self.get_attendance_by_date(today)
    
    def get_statistics(self):
        """Get attendance statistics"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Today's date (used for users and attendance)
        today = datetime.now().strftime('%Y-%m-%d')
        
        # Total users
        cursor.execute('SELECT COUNT(*) FROM users')
        total_users = cursor.fetchone()[0]
        
        # New users registered today
        cursor.execute('SELECT COUNT(*) FROM users WHERE DATE(registered_date) = ?', (today,))
        new_users_today = cursor.fetchone()[0]
        
        # Today's attendance
        cursor.execute('SELECT COUNT(*) FROM attendance WHERE date = ?', (today,))
        today_attendance = cursor.fetchone()[0]
        
        # Present today
        cursor.execute('SELECT COUNT(*) FROM attendance WHERE date = ? AND status = ?', (today, 'Present'))
        present_today = cursor.fetchone()[0]
        
        conn.close()
        return {
            'total_users': total_users,
            'new_users_today': new_users_today,
            'today_attendance': today_attendance,
            'present_today': present_today
        }
