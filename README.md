# 🚗 Automatic Number Plate Recognition System (ANPR)

An AI-powered Automatic Number Plate Recognition (ANPR) web application that detects vehicle number plates from images and videos and extracts registration numbers using Optical Character Recognition (OCR).

## 📌 Project Overview

The Automatic Number Plate Recognition System is developed using Python, YOLO, OpenCV, EasyOCR, and Flask.

The application allows users to upload vehicle images and videos, detect number plates, recognize registration numbers, and display the results through a web interface.

## ✨ Features

- 📷 Image-based number plate detection
- 🎥 Video-based number plate detection
- 🔍 Number plate detection using YOLO
- 🔠 Text recognition using EasyOCR
- 🟩 Green bounding boxes around detected number plates
- 📊 Display recognized registration numbers
- 📈 Confidence score for detected plates
- 🌐 User-friendly Flask web interface

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| YOLO (Ultralytics) | Number plate detection |
| OpenCV | Image and video processing |
| EasyOCR | Number plate text recognition |
| Flask | Web application framework |
| HTML | Web page structure |
| CSS | User interface styling |
| JavaScript | Frontend functionality |

## 📂 Project Structure

```text
ANPR-Automatic-Number-Plate-Recognition/
│
├── app.py
├── config.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── best.pt
│
├── templates/
│   ├── base.html
│   ├── dashboard.html
│   ├── reports.html
│   ├── detect.html
│   ├── vehicles.html
│   └── violations.html
│
└── static/
    ├── css/
    └── js/
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/kmangadevi733-rgb/ANPR-Automatic-Number-Plate-Recognition.git
```

### 2. Navigate to Project Folder

```bash
cd ANPR-Automatic-Number-Plate-Recognition
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000/
```

## 🔄 How It Works

1. User uploads a vehicle image or video.
2. YOLO model detects the number plate.
3. OpenCV processes the detected plate region.
4. EasyOCR extracts the registration number.
5. The application displays the detected plate and recognition results.

## 📸 Project Screenshots

Add your actual application screenshots here.

### Dashboard
<img width="1599" height="899" alt="WhatsApp Image 2026-12-07 at 7 45 30 PM" src="https://github.com/user-attachments/assets/7036f318-b43c-4a26-a93f-d72ac041ae51" />


### Image Number Plate Detection
<img width="1599" height="899" alt="WhatsApp Image 2026-12-07 at 7 46 34 PM" src="https://github.com/user-attachments/assets/f6ad9fc9-e64e-4a60-b608-56af37b24a8b" />


### Demo Video Number Plate Detection
https://youtu.be/iE88N2-0J3c

## 🎯 Project Objectives

- Automate vehicle number plate detection.
- Extract vehicle registration numbers using OCR.
- Apply Deep Learning and Computer Vision to real-world applications.
- Develop an interactive web-based ANPR system.

## 🚀 Future Enhancements

- Improve number plate detection accuracy.
- Enhance OCR recognition performance.
- Implement real-time vehicle detection.
- Support multiple vehicle tracking.
- Optimize video processing speed.

## 👩‍💻 Author

**Manga Devi**

GitHub: [kmangadevi733-rgb](https://github.com/kmangadevi733-rgb)

## ⭐ Support

If you find this project interesting, consider giving this repository a star!

---

**Developed using Python, YOLO, OpenCV, EasyOCR and Flask.**
