# 🎨 Cartoonify Image | AI-Powered Artistic Photo Editor

A sophisticated, full-stack Computer Vision web application that transforms standard photographs into diverse artistic styles. This project leverages **Python**, **Flask**, and **OpenCV** to bridge the gap between traditional image processing and modern AI stylization.



## 🚀 Key Features

* **Classic Cartoon (Interactive):** Utilizes **Bilateral Filtering** to smooth colors while preserving edges, combined with **Adaptive Thresholding** to create ink-like outlines.
* **Neural AI Style:** Leverages **Domain Transform Filtering** (via `cv2.stylization`) for high-end non-photorealistic rendering that mimics professional brushstrokes.
* **Neon Glow:** Employs **Canny Edge Detection**, **Dilation**, and **Gaussian Blur** to create a vibrant light-bleed "neon" effect.
* **Manga Style:** Implemented using **Global Binary Thresholding** for a high-contrast, Japanese ink-style look.
* **Pencil Sketch:** Achieved through **Inversion** and **Gaussian Blurring** to mimic hand-drawn graphite art.
* **Real-Time Tuning:** Interactive UI sliders allow users to adjust **Edge Thickness** (Block Size) and **Color Smoothness** (Sigma Color) in real-time.

## 🛠️ Tech Stack

* **Language:** Python 3.9+
* **Web Framework:** Flask
* **Libraries:** OpenCV (cv2), NumPy, Werkzeug
* **Frontend:** HTML5, CSS3 (Modern Glassmorphism), JavaScript

## 📂 Project Structure

```text
CartoonifierProject/
├── app.py              # Flask Backend & Style Routing
├── cartoon.py          # OpenCV Image Processing Engine
├── static/
│   ├── css/style.css   # Custom Glassmorphism UI Styles
│   └── uploads/        # Directory for processing images
├── templates/
│   └── index.html      # Responsive Frontend with Loading States
└── requirements.txt    # List of required Python package
```
## 🚀 Quick Start
1. Clone the repo: `git clone https://github.com/rehmatkaur25/Cartoonify-Image.git`
2. Install dependencies: `pip install -r requirements.txt`
3. Run the app: `python app.py`
4. Access at: `http://127.0.0.1:5000`
   
## ⚙️ Installation & Setup
 **Run the Application**;
   ```bash
   cd Cartoonify-Image
   python3 app.py
 ```

 ## 🧪 The Science Behind the Art
**The project utilizes several core Computer Vision principles**:

* **Grayscale Conversion**: Simplifies image data for edge detection.

* **Median Blurring**: Reduces image noise to ensure clean edge lines.

* **Bilateral Filtering**: Smoothens color regions while maintaining high-contrast edges—essential for the "beautify" effect.

* **Bitwise Masking**: The final step where the "ink" edges are combined with the "painted" colors.
   
