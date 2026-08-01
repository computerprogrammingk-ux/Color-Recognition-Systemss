import tkinter as tk
import customtkinter as ctk
from PIL import Image, ImageTk, ImageGrab
import cv2
import os
import datetime
from tkinter import filedialog, messagebox
from camera import Camera
from color_detector import ColorDetector

# Set appearance and theme
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class ColorRecognitionApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Window Setup
        self.title("Color Recognition System")
        self.geometry("1200x750")
        self.resizable(False, False)
        
        # Professional Slate Theme Background
        self.configure(fg_color="#1E222A")

        # Initialize Logic
        self.camera = Camera()
        self.detector = ColorDetector("colors.csv")
        self.is_camera_active = False
        self.current_image = None  # For opened images
        self.display_image = None  # Image currently shown on canvas
        self.last_detected_rgb = (0, 0, 0)
        self.last_detected_name = "None"
        self.last_detected_hex = "#000000"

        # UI Layout
        self._setup_ui()
        
        # Start background update loop
        self.update_loop()

    def _setup_ui(self):
        # Configure Grid
        self.grid_columnconfigure(0, weight=3) # Left: Preview
        self.grid_columnconfigure(1, weight=1) # Right: Panel
        self.grid_rowconfigure(0, weight=1)

        # --- Left Side: Preview Area ---
        self.preview_frame = ctk.CTkFrame(self, corner_radius=15, fg_color="#1E222A")
        self.preview_frame.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")
        
        # Canvas background (slightly darker for contrast with images)
        self.canvas = tk.Canvas(self.preview_frame, bg="#14171D", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True, padx=10, pady=10)
        self.canvas.bind("<Button-1>", self.on_canvas_click)

        # --- Right Side: Control Panel ---
        self.control_panel = ctk.CTkFrame(self, corner_radius=15, width=300, fg_color="#1E222A")
        self.control_panel.grid(row=0, column=1, padx=(0, 20), pady=20, sticky="nsew")
        self.control_panel.grid_propagate(False)

        # Title
        self.title_label = ctk.CTkLabel(
            self.control_panel, 
            text="Color Recognition System", 
            font=ctk.CTkFont(size=20, weight="bold"),
            text_color="#ECF0F1"
        )
        self.title_label.pack(pady=(30, 20))

        # Color Info Section
        self.info_frame = ctk.CTkFrame(self.control_panel, fg_color="transparent")
        self.info_frame.pack(fill="x", padx=20, pady=10)

        self.create_info_row("Detected Color:", "color_name_label", "None")
        self.create_info_row("RGB:", "rgb_label", "0, 0, 0")
        self.create_info_row("HEX:", "hex_label", "#000000")

        # Color Preview Box
        self.color_preview_box = ctk.CTkFrame(
            self.control_panel, 
            height=110, 
            width=220, 
            fg_color="#000000", 
            corner_radius=10, 
            border_width=2, 
            border_color="#34495E"
        )
        self.color_preview_box.pack(pady=20)
        self.color_preview_box.pack_propagate(False)

        # Buttons Section
        self.button_frame = ctk.CTkFrame(self.control_panel, fg_color="transparent")
        self.button_frame.pack(fill="x", padx=20, pady=(10, 0))

        # Formal & Balanced Button Palette
        self.btn_start = self.create_button("Start Camera", self.start_camera, fg_color="#2980B9", hover_color="#1F618D")
        self.btn_stop = self.create_button("Stop Camera", self.stop_camera, state="disabled", fg_color="#2980B9", hover_color="#1F618D")
        self.btn_open = self.create_button("Open Image", self.open_image, fg_color="#34495E", hover_color="#2C3E50")
        self.btn_save = self.create_button("Save Result", self.save_result, fg_color="#27AE60", hover_color="#1E8449")
        self.btn_exit = self.create_button("Exit", self.on_closing, fg_color="#C0392B", hover_color="#922B21")

    def create_info_row(self, label_text, attr_name, default_val):
        row = ctk.CTkFrame(self.info_frame, fg_color="transparent")
        row.pack(fill="x", pady=5)
        
        lbl = ctk.CTkLabel(row, text=label_text, font=ctk.CTkFont(size=14, weight="bold"), text_color="#BDC3C7")
        lbl.pack(side="left")
        
        val_lbl = ctk.CTkLabel(row, text=default_val, font=ctk.CTkFont(size=14), text_color="#FFFFFF")
        val_lbl.pack(side="right")
        setattr(self, attr_name, val_lbl)

    def create_button(self, text, command, **kwargs):
        btn = ctk.CTkButton(
            self.button_frame, 
            text=text, 
            command=command, 
            corner_radius=10, 
            height=40, 
            font=ctk.CTkFont(size=14, weight="bold"), 
            **kwargs
        )
        btn.pack(fill="x", pady=8)
        return btn

    def start_camera(self):
        if self.camera.start():
            self.is_camera_active = True
            self.current_image = None # Clear static image
            self.btn_start.configure(state="disabled")
            self.btn_stop.configure(state="normal")
        else:
            messagebox.showerror("Error", "Could not access the camera.")

    def stop_camera(self):
        self.camera.stop()
        self.is_camera_active = False
        self.btn_start.configure(state="normal")
        self.btn_stop.configure(state="disabled")
        self.canvas.delete("all")

    def open_image(self):
        self.stop_camera()
        file_path = filedialog.askopenfilename(filetypes=[("Image Files", "*.jpg *.png *.jpeg *.bmp")])
        if file_path:
            img = Image.open(file_path)
            # Resize image to fit canvas while maintaining aspect ratio
            canvas_w = self.canvas.winfo_width()
            canvas_h = self.canvas.winfo_height()
            if canvas_w <= 1 or canvas_h <= 1:
                canvas_w, canvas_h = 850, 650 # Fallback if not rendered yet
            
            img.thumbnail((canvas_w, canvas_h))
            self.current_image = img
            self.show_image(img)

    def show_image(self, pil_img):
        self.display_image = ImageTk.PhotoImage(pil_img)
        self.canvas.delete("all")
        # Center the image
        x = (self.canvas.winfo_width() - pil_img.width) // 2
        y = (self.canvas.winfo_height() - pil_img.height) // 2
        self.canvas.create_image(x, y, image=self.display_image, anchor="nw")

    def on_canvas_click(self, event):
        x, y = event.x, event.y

        if self.is_camera_active:
            frame = self.camera.get_frame()
            if frame is not None:
                # Map canvas click to frame coordinates
                canvas_w = self.canvas.winfo_width()
                canvas_h = self.canvas.winfo_height()
                frame_h, frame_w, _ = frame.shape
                
                # Aspect ratio fitting logic
                scale = min(canvas_w / frame_w, canvas_h / frame_h)
                new_w = int(frame_w * scale)
                new_h = int(frame_h * scale)
                offset_x = (canvas_w - new_w) // 2
                offset_y = (canvas_h - new_h) // 2
                
                if offset_x <= x < offset_x + new_w and offset_y <= y < offset_y + new_h:
                    img_x = int((x - offset_x) / scale)
                    img_y = int((y - offset_y) / scale)

                    # Clamp boundaries to prevent IndexError
                    img_x = min(max(0, img_x), frame_w - 1)
                    img_y = min(max(0, img_y), frame_h - 1)

                    # Ensure standard Python integers for compatibility with pandas/detector
                    r = int(frame[img_y, img_x][0])
                    g = int(frame[img_y, img_x][1])
                    b = int(frame[img_y, img_x][2])

                    self.update_color_info(r, g, b)

        elif self.current_image:
            # Map canvas click to image coordinates
            canvas_w = self.canvas.winfo_width()
            canvas_h = self.canvas.winfo_height()
            img_w, img_h = self.current_image.size
            
            offset_x = (canvas_w - img_w) // 2
            offset_y = (canvas_h - img_h) // 2
            
            if offset_x <= x < offset_x + img_w and offset_y <= y < offset_y + img_h:
                img_x = x - offset_x
                img_y = y - offset_y

                # Clamp boundaries
                img_x = min(max(0, img_x), img_w - 1)
                img_y = min(max(0, img_y), img_h - 1)

                rgb_vals = self.current_image.getpixel((img_x, img_y))[:3]
                r, g, b = int(rgb_vals[0]), int(rgb_vals[1]), int(rgb_vals[2])

                self.update_color_info(r, g, b)

    def update_color_info(self, r, g, b):
        print("Clicked RGB:", r, g, b)

        name, hex_val = self.detector.get_color_name(r, g, b)

        print("Detected:", name, hex_val)

        self.last_detected_rgb = (r, g, b)
        self.last_detected_name = name
        self.last_detected_hex = hex_val

        self.color_name_label.configure(text=str(name))
        self.rgb_label.configure(text=f"{r}, {g}, {b}")
        self.hex_label.configure(text=str(hex_val))

        try:
            self.color_preview_box.configure(fg_color=hex_val)
        except Exception:
            fallback_hex = self.detector.rgb_to_hex(r, g, b)
            self.color_preview_box.configure(fg_color=fallback_hex)

    def save_result(self):
        if self.last_detected_name == "None":
            messagebox.showwarning("Warning", "No color detected yet.")
            return

        # Ensure directories exist
        os.makedirs("assets/saved_results", exist_ok=True)
        os.makedirs("assets/screenshots", exist_ok=True)

        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"result_{timestamp}"
        
        # Save screenshot of the canvas
        try:
            x0 = self.canvas.winfo_rootx()
            y0 = self.canvas.winfo_rooty()
            x1 = x0 + self.canvas.winfo_width()
            y1 = y0 + self.canvas.winfo_height()
            screenshot = ImageGrab.grab(bbox=(x0, y0, x1, y1))
            screenshot.save(f"assets/screenshots/{filename}.png")
        except Exception as e:
            print(f"Screenshot error: {e}")

        # Save text result
        result_text = (
            f"Date/Time: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
            f"Color Name: {self.last_detected_name}\n"
            f"RGB: {self.last_detected_rgb}\n"
            f"HEX: {self.last_detected_hex}\n"
        )
        
        with open(f"assets/saved_results/{filename}.txt", "w") as f:
            f.write(result_text)
            
        messagebox.showinfo("Success", f"Result saved as {filename}")

    def update_loop(self):
        if self.is_camera_active:
            frame = self.camera.get_frame()
            if frame is not None:
                # Resize frame to fit canvas
                canvas_w = self.canvas.winfo_width()
                canvas_h = self.canvas.winfo_height()
                if canvas_w > 1 and canvas_h > 1:
                    pil_img = Image.fromarray(frame)
                    pil_img.thumbnail((canvas_w, canvas_h))
                    self.show_image(pil_img)
        
        self.after(30, self.update_loop)

    def on_closing(self):
        self.camera.stop()
        self.destroy()

if __name__ == "__main__":
    app = ColorRecognitionApp()
    app.protocol("WM_DELETE_WINDOW", app.on_closing)
    app.mainloop()