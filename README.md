# 🌿 Plant Disease Identification System

![Python](https://img.shields.io/badge/Python-3.10-blue)
![TensorFlow](https://img.shields.io/badge/TensorFlow-Deep%20Learning-orange)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-green)
![Streamlit](https://img.shields.io/badge/Streamlit-Frontend-red)
![Docker](https://img.shields.io/badge/Docker-Containerization-blue)

An **AI-powered web application** that identifies **Potato and Tomato plant diseases** from leaf images using **Deep Learning (CNNs)** with a modern **FastAPI + Streamlit** architecture.

---

## 🚀 Project Overview

Plant diseases can significantly reduce crop yield if not detected early.  
This project provides a **real-time, web-based solution** that allows users to upload plant leaf images and instantly receive **disease predictions with confidence scores**.

The application is designed to be:

- ✅ Accurate  
- ✅ Scalable  
- ✅ User-friendly  
- ✅ Docker & Cloud ready  

---

## 🧠 Key Features

- 🌱 Supports **Potato & Tomato** leaf disease detection  
- 🧠 CNN-based Deep Learning models (TensorFlow / Keras)  
- ⚡ FastAPI REST API for model inference  
- 🎨 Interactive Streamlit Web UI  
- 📊 Confidence score with predictions  
- 🐳 Fully Dockerized  
- ☁️ Ready for Azure & Google Cloud deployment  

---

## 🏗️ Tech Stack

| Layer | Technology |
|-----|-----------|
| Programming Language | Python 3.10 |
| Deep Learning | TensorFlow / Keras |
| Backend API | FastAPI |
| Frontend UI | Streamlit |
| Containerization | Docker |
| Deployment | Docker Hub, Azure, Google Cloud |

---

## 📂 Project Structure

```text
plant_disease_identification/
│
├── main.py              # FastAPI backend
├── app.py               # Streamlit frontend
├── start.sh             # Runs FastAPI & Streamlit
├── requirements.txt     # Dependencies
├── models/
│   ├── potato_1.keras
│   └── tomato_1.keras
├── screenshots/
│       ├── image%201.png
│       └── image%202.png
├── Dockerfile
└── README.md
```

## 🔄 Application Workflow

1. User selects **Plant Type** (Potato / Tomato)
2. Uploads a **leaf image**
3. Streamlit sends the image to FastAPI
4. CNN model performs inference
5. Disease name & confidence score displayed

## 🖥️ Application Screenshots

### [🔹 Home & Image Upload ](screenshots/image%201.png)
### [🔹 Prediction Result](screenshots/image%202.png)

## ⚙️ Run Locally (Without Docker)

```bash
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 8000
streamlit run app.py
```

## 🐳 Run Using Docker

```bash
docker build -t plant-disease-identification .
docker run -p 8000:8000 -p 8501:8501 plant-disease-identification
```

## 🌐 Access Application

- **FastAPI API** → http://localhost:8000  
- **Streamlit UI** → http://localhost:8501

## 🐳 Docker Image

The application is available as a pre-built Docker image on Docker Hub.

👉 **Docker Hub Repository:**  
https://hub.docker.com/r/aravindvojjala/plant-disease-identification

### Pull Image
```bash
docker pull aravindvojjala/plant-disease-identification
```

### Run Image
```bash
docker run -p 8000:8000 -p 8501:8501 aravindvojjala/plant-disease-identification
```

### Stop Container
```bash
docker ps
docker stop <container_id>
```
