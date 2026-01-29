"""
Face Recognition Module using OpenCV
Handles face detection and recognition using feature matching
"""
import cv2
import numpy as np
import os
import pickle
from datetime import datetime


class FaceRecognitionSystem:
    def __init__(self):
        self.face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        self.known_faces = {}  # Dictionary: name -> face features
        self.load_encodings()
    
    def load_encodings(self):
        """Load saved face encodings from file"""
        if os.path.exists('face_encodings.pkl'):
            try:
                with open('face_encodings.pkl', 'rb') as f:
                    self.known_faces = pickle.load(f)
            except:
                self.known_faces = {}
    
    def save_encodings(self):
        """Save face encodings to file"""
        with open('face_encodings.pkl', 'wb') as f:
            pickle.dump(self.known_faces, f)
    
    def detect_faces(self, image):
        """Detect faces in an image"""
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        faces = self.face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(30, 30)
        )
        return faces, gray
    
    def extract_face_features(self, face_roi):
        """Extract features from a face ROI using histogram"""
        # Resize to standard size
        face_resized = cv2.resize(face_roi, (100, 100))
        
        # Calculate histogram as feature vector
        hist = cv2.calcHist([face_resized], [0, 1, 2], None, [8, 8, 8], [0, 256, 0, 256, 0, 256])
        hist = cv2.normalize(hist, hist).flatten()
        
        return hist
    
    def compare_faces(self, features1, features2, threshold=0.7):
        """Compare two face feature vectors"""
        # Use correlation coefficient
        correlation = cv2.compareHist(features1, features2, cv2.HISTCMP_CORREL)
        return correlation >= threshold
    
    def encode_face(self, image_path):
        """
        Encode a face from an image file
        Returns: face features if found, None otherwise
        """
        try:
            if not os.path.exists(image_path):
                print(f"Image file not found: {image_path}")
                return None
            
            image = cv2.imread(image_path)
            if image is None:
                print(f"Failed to load image: {image_path}")
                return None
            
            face_rects, gray = self.detect_faces(image)
            
            if len(face_rects) == 0:
                print("No face detected in image")
                return None
            elif len(face_rects) > 1:
                print(f"Multiple faces detected ({len(face_rects)}). Only one face allowed.")
                return None
            else:
                # Exactly one face detected
                x, y, w, h = face_rects[0]
                roi = image[y:y+h, x:x+w]
                
                # Validate ROI size
                if w < 30 or h < 30:
                    print("Face region too small")
                    return None
                
                features = self.extract_face_features(roi)
                return features
        except Exception as e:
            print(f"Error encoding face: {e}")
            import traceback
            traceback.print_exc()
            return None
    
    def register_face(self, name, image_path):
        """
        Register a new face
        Returns: True if successful, False otherwise
        """
        try:
            features = self.encode_face(image_path)
            if features is not None:
                self.known_faces[name] = features
                self.save_encodings()
                print(f"Face registered successfully for: {name}")
                return True
            else:
                print(f"Failed to register face for: {name}")
                return False
        except Exception as e:
            print(f"Error in register_face: {e}")
            import traceback
            traceback.print_exc()
            return False
    
    def recognize_face(self, frame):
        """
        Recognize faces in a frame
        Returns: List of (name, location) tuples
        """
        recognized_faces = []
        
        try:
            face_rects, gray = self.detect_faces(frame)
            
            for (x, y, w, h) in face_rects:
                roi = frame[y:y+h, x:x+w]
                features = self.extract_face_features(roi)
                
                best_match = None
                best_confidence = 0.0
                
                # Compare with known faces
                for name, known_features in self.known_faces.items():
                    correlation = cv2.compareHist(features, known_features, cv2.HISTCMP_CORREL)
                    if correlation > best_confidence:
                        best_confidence = correlation
                        best_match = name
                
                # Threshold for recognition (0.7 = 70% similarity)
                if best_match and best_confidence >= 0.7:
                    name = best_match
                else:
                    name = "Unknown"
                
                recognized_faces.append((name, (x, y, x+w, y+h)))
        except Exception as e:
            print(f"Error recognizing face: {e}")
        
        return recognized_faces
    
    def capture_image(self, camera_index=0):
        """
        Capture an image from webcam.
        Tries multiple camera indices and warms up the camera before capturing.
        Returns: frame if successful, None otherwise.
        """
        # Try a few possible camera indices (for laptops/external webcams)
        tried_indices = []
        for idx in [camera_index, 0, 1, 2, 3]:
            if idx in tried_indices:
                continue
            tried_indices.append(idx)

            try:
                cap = cv2.VideoCapture(idx, cv2.CAP_DSHOW)
            except Exception:
                cap = cv2.VideoCapture(idx)

            if not cap.isOpened():
                cap.release()
                continue

            # Warm up the camera (read a few frames)
            for _ in range(5):
                ret, frame = cap.read()
                if not ret:
                    continue

            ret, frame = cap.read()
            cap.release()

            if ret and frame is not None:
                print(f"Captured image from camera index {idx}")
                return frame

        print("Failed to capture image from any camera index")
        return None
    
    def save_captured_image(self, frame, filepath):
        """Save captured frame to file"""
        cv2.imwrite(filepath, frame)
        return os.path.exists(filepath)
