# Color Recognition System

## Project Description

Color Recognition System is a desktop application developed using **Python**, **OpenCV**, and **CustomTkinter**. The application recognizes colors from a live webcam or from an uploaded image. When the user clicks on any point in the image, the program identifies the nearest color and displays its **Color Name**, **RGB**, and **HEX** values.

---

# Project Features

- Live webcam preview inside the application.
- Detect colors by clicking on the webcam or uploaded image.
- Display the detected color name.
- Display RGB values.
- Display HEX color code.
- Display a color preview box.
- Open images from the computer.
- Save color detection results.
- Save screenshots automatically.
- Modern graphical user interface using CustomTkinter.

---

# Project Structure

```text
COLOR-RECOGNITION-SYSTEM/
│
├── assets/
│   └── images/
│       ├── icon.png
│       └── logo.png
│
├── images/
│
├── app.py
├── camera.py
├── color_detector.py
├── colors.csv
├── gui.py
├── images_test.png
├── README.md
├── requirements.txt
│
└── __pycache__/
```

---

# Technologies Used

- Python 3.13
- OpenCV
- CustomTkinter
- Pillow
- Pandas
- NumPy
- Tkinter

---

# Download the Project from GitHub

### Method 1: Download ZIP

1. Open the GitHub repository.
2. Click the **Code** button.
3. Select **Download ZIP**.
4. Extract the ZIP file to any folder on your computer.

---

### Method 2: Clone Using Git

Open Terminal or Command Prompt and run:

```bash
git clone https://github.com/YourUsername/Color-Recognition-System.git
```

Then move to the project folder:

```bash
cd Color-Recognition-System
```

---

# Install Required Libraries

Before running the project, install all required libraries using:

```bash
pip install -r requirements.txt
```

If the above command does not work, install the libraries individually:

```bash
pip install opencv-python
pip install customtkinter
pip install pillow
pip install pandas
pip install numpy
```

---

# Run the Project

Open the project folder in Visual Studio Code.

Open the integrated Terminal.

Run the following command:

```bash
python app.py
```

If Python 3 is installed using the **py** launcher, use:

```bash
py app.py
```

The application window will open automatically.

---

# How to Use the Application

## Camera Mode

1. Open the application.
2. Click **Start Camera**.
3. The webcam will start inside the application.
4. Click anywhere on the camera image.
5. The application displays:
   - Color Name
   - RGB Value
   - HEX Value
   - Color Preview
6. Click **Save Result** to save the detected color information.
7. Click **Stop Camera** to stop the webcam.

---

## Image Mode

1. Click **Open Image**.
2. Select an image from your computer.
3. The image will appear inside the application.
4. Click any point in the image.
5. The application detects the selected color.
6. Click **Save Result** if you want to save the result.

---

# Output Information

The application displays:

- Color Name
- RGB Values
- HEX Color Code
- Color Preview Box

Example:

```text
Color Name : Blue

RGB : (0, 0, 255)

HEX : #0000FF
```

---

# Saved Files

The application automatically creates the following folders if they do not exist:

```text
assets/
│
├── saved_results/
└── screenshots/
```

Each saved result includes:

- Screenshot
- Color Name
- RGB Value
- HEX Value
- Date and Time

---

# Color Database

The application uses the **colors.csv** file, which contains a large database of predefined colors.

Each record includes:

- Color Name
- HEX Code
- RGB Values

The nearest color is determined using the **Euclidean Distance** algorithm.

---

# Future Improvements

- Real-time color detection.
- Color history.
- Export results to PDF.
- Copy RGB and HEX values.
- Arabic language support.
- Camera zoom.
- Crosshair color picker.
- Dark and Light themes.

---



---

# License

This project was developed for educational purposes. It may be used, modified, and distributed for educational and non-commercial use.