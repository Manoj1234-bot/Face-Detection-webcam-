# 📷 Face Detection using OpenCV

A real-time **Face Detection** application built using **Python** and **OpenCV**. This project uses OpenCV's pre-trained **Haar Cascade Classifier** to detect human faces from a webcam feed. It also supports **optional eye detection**, displays the number of detected faces, shows the current FPS (Frames Per Second), and allows users to capture snapshots while the application is running. 

---

# ✨ Features

* 📷 Real-time face detection using webcam
* 😀 Detects multiple faces simultaneously
* 👀 Optional eye detection (toggle ON/OFF)
* 📊 Live FPS (Frames Per Second) counter
* 🔢 Displays total number of detected faces
* 📸 Save snapshots with a single key press
* ⚡ Fast detection using Haar Cascade Classifier
* 🖥️ Easy-to-use command-line application

---

# 🛠️ Technologies Used

* Python 3
* OpenCV (cv2)
* Haar Cascade Classifier

---

# 📁 Project Structure

```text
face-detection/
│── Face_detector.py
│── Requirements.txt
│── README.md
├── snapshots/
│   └── (saved images)
```

---

# 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/Manoj1234-bot/Face-Detection-webcam-.git
```

### 2. Navigate to the project folder

```bash
cd face-detection
```

### 3. Install dependencies

```bash
pip install -r Requirements.txt
```

or

```bash
pip install opencv-python
```

---

# ▶️ Run the Project

```bash
python Face_detector.py
```

Make sure your webcam is connected before running the application. 

---

# 🎮 Controls

| Key   | Action                      |
| ----- | --------------------------- |
| **Q** | Quit the application        |
| **S** | Save a snapshot             |
| **E** | Toggle eye detection ON/OFF |

These controls are implemented directly in the application. 

---

# ⚙️ How It Works

1. Loads OpenCV's pre-trained Haar Cascade models for face and eye detection.
2. Opens the system webcam and captures video frames.
3. Converts each frame into grayscale for faster processing.
4. Detects faces using the Haar Cascade classifier.
5. Draws green rectangles around detected faces.
6. Optionally detects eyes inside each detected face.
7. Displays the FPS counter and number of detected faces.
8. Allows users to save snapshots or quit using keyboard shortcuts. 

---

# 📚 What I Learned

* Learned how to use **OpenCV** for real-time computer vision by capturing webcam video, processing image frames, and detecting faces using Haar Cascade classifiers.
* Improved my understanding of image preprocessing, object detection, OpenCV drawing functions, keyboard event handling, FPS calculation, and real-time video processing.

---

# 🚀 Future Improvements

* 😊 Face Recognition using Deep Learning
* 🎭 Emotion Detection
* 😷 Face Mask Detection
* 👥 Face Attendance System
* 📹 Video File Detection
* 🤖 Age and Gender Prediction
* ☁️ Real-time Face Detection in Browser
* 🧠 YOLO or MediaPipe-based Detection
* 🌐 Flask Web Interface

---

# 👨‍💻 Author

**Manoj S**

---

⭐ **If you found this project useful, consider giving it a ⭐ Star on GitHub. Feedback and contributions are always welcome!**
