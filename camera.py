import cv2
import threading
from PIL import Image, ImageTk

class Camera:
    def __init__(self, camera_index=0):
        self.camera_index = camera_index
        self.cap = None
        self.is_running = False
        self.current_frame = None
        self.lock = threading.Lock()

    def start(self):
        """Starts the camera stream in a separate thread."""
        if self.is_running:
            return False
        
        self.cap = cv2.VideoCapture(self.camera_index)
        if not self.cap.isOpened():
            return False
            
        self.is_running = True
        self.thread = threading.Thread(target=self._update_frame, daemon=True)
        self.thread.start()
        return True

    def _update_frame(self):
        """Internal method to continuously read frames from the camera."""
        while self.is_running:
            ret, frame = self.cap.read()
            if ret:
                # Convert BGR to RGB
                frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                with self.lock:
                    self.current_frame = frame_rgb
            else:
                self.is_running = False
                break

    def get_frame(self):
        """Returns the current frame."""
        with self.lock:
            return self.current_frame

    def stop(self):
        """Stops the camera and releases resources."""
        self.is_running = False
        if hasattr(self, 'thread'):
            self.thread.join(timeout=1.0)
        if self.cap:
            self.cap.release()
            self.cap = None
        self.current_frame = None

    def __del__(self):
        self.stop()
