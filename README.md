# Lane Detection with OpenCV

**Author:** Lakshay Naresh Ramchandani – MS Data Science, University of Pennsylvania  
**Tech Stack:** Python, OpenCV, NumPy, Matplotlib

This repository contains a computer vision pipeline for detecting lane lines on a road from a static image. It uses classical image processing techniques to identify lane markings, a foundational task in the development of autonomous driving systems and advanced driver-assistance systems (ADAS).

## 🚀 Features

- **Classical CV Pipeline:** Implements a complete, multi-step image processing workflow:
    1. Grayscale Conversion
    2. Gaussian Blurring for noise reduction
    3. Canny Edge Detection to identify potential lane lines
    4. Region of Interest (ROI) Masking to focus on the road
    5. Hough Transform to detect straight lines from the edges
- **Modular & Reusable Code:** The project is structured with a `src/` directory containing a clean, documented, and reusable pipeline script.
- **Automated CI/CD Pipeline:** Includes a Continuous Integration (CI) workflow with GitHub Actions (`.github/workflows/ci.yml`) that automatically runs the entire lane detection pipeline on every push and pull request, ensuring the code is always functional.
- **Reproducible Environment:** The `requirements.txt` file is pinned with specific versions to guarantee that the project runs consistently across different environments.
- **Analytical Notebook:** A clean Jupyter notebook is provided for visualizing each step of the image processing pipeline and for interactive analysis.

<!-- ## 📂 Project Structure

A clean and scalable project structure designed for clarity and maintainability.

lane-detection-cv/
├── .github/
│   └── workflows/
│       └── ci.yml            # Automated CI/CD pipeline workflow
├── .gitignore                # Standard file to ignore Python artifacts
├── README.md                 # You are here!
├── requirements.txt          # Project dependencies
├── data/
│   └── road.png              # Input road image
├── notebooks/
│   └── lane_detection_analysis.ipynb # Notebook for step-by-step visualization
├── results/
│   ├── README.md             # Explanation of the results directory
│   └── lanes_detected.png    # Output image with detected lanes
└── src/
├── init.py
├── lane_detector.py      # Core lane detection functions
└── pipeline.py           # Main executable pipeline script -->


## ⚡ Setup & Installation

1.  **Clone the repository:**
    ```bash
    git clone <your-repo-url>
    cd lane-detection-cv
    ```

2.  **Create and activate a virtual environment (recommended):**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install the required dependencies from `requirements.txt`:**
    ```bash
    pip install -r requirements.txt
    ```

## ▶️ How to Run the Pipeline

You can run the full lane detection pipeline from the command line. This will process the image from the `data/` folder and save the output to the `results/` folder.

#### **Run the Main Pipeline Script:**
```bash
python src/pipeline.py
After running, a new lanes_detected.png file will be created in the results/ folder.

Interactive Analysis in Jupyter:
Start the Jupyter Notebook server:

Bash

jupyter notebook
Open the analysis notebook:
Navigate to notebooks/lane_detection_analysis.ipynb to see a visual, step-by-step breakdown of the computer vision techniques used.

💡 Project Motivation
This project was built to create a clean, understandable, and reusable implementation of a classic computer vision task. It serves as a foundational example of how to structure a CV project with modular code, automated testing, and clear documentation—moving beyond a simple script to a legitimate, maintainable software pipeline.

📝 Author: Lakshay Naresh Ramchandani

