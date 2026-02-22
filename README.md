<div align="center">

# 🎨 Real-Time Color Detection using OpenCV

<p>
  <img src="https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/OpenCV-4.x-green?style=for-the-badge&logo=opencv&logoColor=white" />
  <img src="https://img.shields.io/badge/NumPy-1.x-orange?style=for-the-badge&logo=numpy&logoColor=white" />
</p>

A real-time color detection system that identifies and tracks **yellow objects** in video streams using **HSV color space** conversion, contour detection, and bounding box drawing.

</div>

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [How It Works](#-how-it-works)
- [Project Structure](#-project-structure)
- [Prerequisites](#-prerequisites)
- [Installation](#-installation)
- [Usage](#-usage)
- [Configuration](#-configuration)
- [Screenshots](#-screenshots)
- [License](#-license)

---

## 🔍 Overview

This project demonstrates **computer vision** techniques for real-time color detection. It processes video frames to detect objects of a specific color (default: yellow) using the **HSV (Hue, Saturation, Value)** color space, which is more robust than RGB for color-based segmentation under varying lighting conditions.

---

## ✨ Features

| Feature                      | Description                                              |
| ---------------------------- | -------------------------------------------------------- |
| 🎥 **Real-Time Processing**   | Frame-by-frame video analysis with live display          |
| 🔲 **Bounding Box Detection** | Draws green rectangles around detected objects           |
| 🎯 **HSV Color Space**        | Robust color detection independent of lighting           |
| 🧹 **Noise Reduction**        | Gaussian blur + morphological operations for clean masks |
| 📊 **Dual Display**           | Shows both original frame and binary mask simultaneously |
| ⚙️ **Configurable**           | Easily change target color by modifying BGR values       |

---

## 🧠 How It Works

```
┌─────────────┐    ┌──────────────┐    ┌───────────────┐    ┌──────────────┐
│  Read Frame  │───▶│ BGR → HSV    │───▶│ Gaussian Blur │───▶│  Color Mask  │
│  from Video  │    │ Conversion   │    │   (5×5)       │    │ (inRange)    │
└─────────────┘    └──────────────┘    └───────────────┘    └──────┬───────┘
                                                                   │
┌─────────────┐    ┌──────────────┐    ┌───────────────┐           │
│  Display     │◀──│  Bounding    │◀──│   Find        │◀──────────┘
│  Results     │    │  Boxes       │    │  Contours     │
└─────────────┘    └──────────────┘    └───────────────┘
```

### Processing Pipeline:

1. **Frame Capture** — Read each frame from the video source
2. **Color Space Conversion** — Convert BGR to HSV for better color segmentation
3. **Gaussian Blur** — Apply 5×5 kernel to reduce noise
4. **Color Masking** — Create binary mask using HSV range thresholds
5. **Morphological Operations** — Apply OPEN and CLOSE operations to clean the mask
6. **Contour Detection** — Find object boundaries in the cleaned mask
7. **Bounding Boxes** — Draw rectangles around detected objects (area > 200px²)

---

## 📁 Project Structure

```
Project 1 Color Detection/
│
├── main.py                  # Main application — video processing & detection loop
├── utils.py                 # Utility functions — HSV limit calculation
├── yello objects.mp4        # Sample video for testing
├── banana_apple.png         # Sample test image
├── images.jpg               # Sample test image
└── README.md                # Project documentation
```

### File Descriptions

| File       | Purpose                                                                                                        |
| ---------- | -------------------------------------------------------------------------------------------------------------- |
| `main.py`  | Core application that captures video frames, applies color detection, and displays results with bounding boxes |
| `utils.py` | Contains `getLimits()` function that dynamically calculates HSV lower/upper bounds from a BGR color input      |

---

## 📦 Prerequisites

- **Python** 3.7 or higher
- **pip** (Python package manager)

---

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/realtime-color-detection.git
cd realtime-color-detection
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install opencv-python numpy
```

---

## ▶️ Usage

### Run the application

```bash
python main.py
```

### Controls

| Key | Action               |
| --- | -------------------- |
| `Q` | Quit the application |

### Output Windows

- **Original** — Shows the video with green bounding boxes around detected objects
- **Mask** — Shows the binary mask highlighting detected color regions

---

## ⚙️ Configuration

### Change Target Color

Edit the `color` variable in `main.py` to detect different colors:

```python
# BGR Format [Blue, Green, Red]
color = [0, 255, 255]    # Yellow (default)
color = [0, 0, 255]      # Red
color = [255, 0, 0]      # Blue
color = [0, 255, 0]      # Green
color = [0, 165, 255]    # Orange
```

### Change Video Source

```python
# Use a video file
cap = cv2.VideoCapture('your_video.mp4')

# Use webcam (camera index 0)
cap = cv2.VideoCapture(0)
```

### Adjust Detection Sensitivity

```python
# Minimum contour area (increase to ignore small objects)
if area > 200:  # Change this value

# HSV range tolerance (in utils.py)
lower = np.array([max(0, h-10), 100, 100])   # ±10 hue tolerance
upper = np.array([min(179, h+10), 255, 255])
```

---

## 📸 Screenshots

### Detection in Action

|         Original Frame with Bounding Boxes         |             Binary Mask              |
| :------------------------------------------------: | :----------------------------------: |
| Green rectangles highlight detected yellow objects | White regions indicate color matches |

---

## 🛠️ Tech Stack

| Technology | Version | Purpose                 |
| ---------- | ------- | ----------------------- |
| Python     | 3.x     | Programming Language    |
| OpenCV     | 4.x     | Computer Vision Library |
| NumPy      | 1.x     | Numerical Computing     |

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

<div align="center">

**Made with ❤️ using Python & OpenCV**

</div>
