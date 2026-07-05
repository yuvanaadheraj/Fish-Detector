# 🐟 Fish Detector

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
  <img src="https://img.shields.io/badge/Flask-Web_Framework-000000?style=for-the-badge&logo=flask&logoColor=white"/>
  <img src="https://img.shields.io/badge/YOLOv8-Ultralytics-111F68?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/OpenCV-Image_Processing-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white"/>
  <img src="https://img.shields.io/badge/Deep_Learning-Computer_Vision-success?style=for-the-badge"/>
</p>

<p align="center">
A Flask-based web application that detects fish in uploaded images using a custom-trained YOLOv8 model. The application provides real-time object detection with annotated bounding boxes through a simple web interface.
</p>

---

# ✨ Features

* 🐟 Fish detection using a custom YOLOv8 model
* 📤 Image upload through a web interface
* 🖼️ Instant annotated detection results
* ⚡ Fast inference using Ultralytics YOLO
* 🎯 Bounding boxes with confidence scores
* 🌐 Lightweight Flask application

---

# 🚀 Getting Started

## 1. Clone the Repository

```bash
git clone https://github.com/raveena31/Fish-Detector.git

cd Fish-Detector
```

---

## 2. Create a Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### macOS/Linux

```bash
python -m venv venv
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Add Model Weights

Place your trained model file in the project root:

```text
fish_detector_model.pt
```

> **Note:** The model weights are excluded from Git due to their large file size.

---

## 5. Run the Application

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

# 📷 Detection Result

<p align="center">
  <img src="screenshots/detection.png" width="800">
</p>

---

# 📂 Project Structure

```text
Fish-Detector/
│
├── app.py
├── fish_detector_model.pt      # YOLOv8 weights (Git ignored)
├── requirements.txt
├── README.md
├── .gitignore
│
├── templates/
│   └── index.html
│
└── screenshots/
    └── detection.png
```

---

# 🛠 Tech Stack

| Technology | Purpose               |
| ---------- | --------------------- |
| Python     | Programming Language  |
| Flask      | Backend Web Framework |
| YOLOv8     | Fish Detection Model  |
| OpenCV     | Image Processing      |
| HTML/CSS   | User Interface        |

---

# 📦 Dependencies

* Flask
* Ultralytics (YOLOv8)
* OpenCV
* NumPy
* Pillow

Install using:

```bash
pip install -r requirements.txt
```

---

# 📄 License

This project is intended for educational and research purposes.
