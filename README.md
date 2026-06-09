---
title: Mineral Classification Demo
emoji: 🪨
colorFrom: blue
colorTo: green
sdk: streamlit
python_version: "3.10"
app_file: app.py
pinned: false
---

# Mineral Classification Demo

A deep learning-powered mineral classification application built with Streamlit and Ultralytics YOLO Classification.

The application enables users to upload mineral images and receive instant predictions along with confidence scores for each mineral class.

Currently, the model can classify the following seven mineral types:

- Biotite
- Bornite
- Chrysocolla
- Malachite
- Muscovite
- Pyrite
- Quartz

---

## Overview

This project demonstrates the deployment of a computer vision model for mineral identification through an interactive web interface.

The application is designed for educational purposes, geological studies, mineral recognition demonstrations, and machine learning portfolio projects.

---

## Features

- Upload mineral images in JPG, JPEG, or PNG format
- Real-time mineral classification
- Confidence score visualization for all classes
- Interactive and user-friendly Streamlit dashboard
- Modular project structure for scalability
- Ready for linting, testing, and CI/CD integration

---

## Supported Mineral Classes

| Mineral |
|----------|
| Biotite |
| Bornite |
| Chrysocolla |
| Malachite |
| Muscovite |
| Pyrite |
| Quartz |

---

## Project Structure

```text
.
├── app.py
├── configs/
│   └── app.yaml
├── models/
│   └── .gitkeep
├── src/
│   └── mineral_classifier/
│       ├── config.py
│       ├── inference.py
│       └── ui.py
├── tests/
│   └── test_inference.py
├── requirements.txt
├── requirements-dev.txt
├── pyproject.toml
└── .github/
    └── workflows/
        └── ci.yml
```

---

## Installation

### 1. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment:

**Linux / macOS**

```bash
source .venv/bin/activate
```

**Windows**

```bash
.venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements-dev.txt
```

---

## Model Setup

Place the trained YOLO classification model in:

```text
models/best.pt
```

Alternatively, modify the model path in:

```text
configs/app.yaml
```

---

## Running the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

The dashboard will be available locally at:

```text
http://localhost:8501
```

---

## Quality Assurance

Run code quality checks:

```bash
ruff check .
```

Run unit tests:

```bash
pytest
```

---

## Technology Stack

- Python 3.10
- Streamlit
- Ultralytics YOLO
- OpenCV
- NumPy
- Pytest
- Ruff

---

## Use Cases

- Mineral identification and recognition
- Geological education and demonstrations
- Computer vision portfolio projects
- Deep learning deployment examples
- Mining and exploration technology showcases

---

## Future Improvements

- Support for additional mineral classes
- Batch image prediction
- Prediction history and analytics
- Model performance dashboard
- Explainable AI (XAI) visualizations
- Mobile-responsive interface enhancements

---

## Disclaimer

This application is intended for educational, research, and demonstration purposes. Prediction accuracy depends on image quality and the performance of the trained model.

---

## Author

**Alifya Awalia Dhiva**

Data Analyst | GIS Analyst | Geology & Mining Professional

- LinkedIn: (https://www.linkedin.com/in/alifyadhiva/)
  
---

## License

This project is licensed under the MIT License.

Feel free to use, modify, and distribute this project for educational and research purposes.
