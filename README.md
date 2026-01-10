# 🌿 Plant Disease Identification System

An AI-powered web application that identifies Potato and Tomato plant diseases from leaf images using Deep Learning.


![Python](https://img.shields.io/badge/Python-3.10-blue.svg)
![TensorFlow](https://img.shields.io/badge/TensorFlow-Deep%20Learning-orange.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-green.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-Frontend-red.svg)
![Docker](https://img.shields.io/badge/Docker-Containerized-blue.svg)
![Status](https://img.shields.io/badge/Status-Production%20Ready-success.svg)

An **AI-powered Plant Disease Identification system** that detects **Potato and Tomato leaf diseases** using **Deep Learning (CNNs)** with a modern **FastAPI + Streamlit** architecture.

---

## 🚀 Project Overview

Plant diseases can significantly reduce crop yield if not detected early.  
This project provides a **real-time, web-based solution** that allows users to upload plant leaf images and instantly receive disease predictions with confidence scores.

The application is designed to be:
- Accurate
- Scalable
- User-friendly
- Cloud & Docker ready

---

## 🧠 Key Features

- 🌱 Supports **Potato & Tomato leaf disease detection**
- 🧠 CNN-based Deep Learning models (TensorFlow/Keras)
- ⚡ FastAPI REST API for predictions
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


⚠️ **Important**: Notice the triple backticks  
(```text) → GitHub uses this to format structure properly.

---

### 3️⃣ Application Workflow

```md
## 🔄 Application Workflow

1. User selects **Plant Type** (Potato / Tomato)
2. Uploads a **leaf image**
3. Streamlit sends image to FastAPI
4. CNN model performs inference
5. Disease name & confidence score displayed

## 🖥️ Application Screenshots

### 🔹 Home Page
![Home UI](assets/screenshots/ui_home.png)

### 🔹 Image Upload
![Upload](assets/screenshots/upload.png)

### 🔹 Prediction Result
![Result](assets/screenshots/result.png)

> 📌 You can add or replace screenshots inside the `assets/screenshots/` folder.
