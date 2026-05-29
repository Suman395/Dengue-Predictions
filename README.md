# 🦟 Dengue Prediction System

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-Web%20API-black.svg)
![Machine Learning](https://img.shields.io/badge/ML-Scikit--Learn-orange.svg)
![Status](https://img.shields.io/badge/Status-Active-success.svg)

---

## 📌 Project Banner

```
AI-Powered Dengue Prediction System
Using Machine Learning & Flask API
```

---

## 📖 Overview

The **Dengue Prediction System** is a lightweight AI-powered web application built using **Flask** and **Scikit-learn**. It predicts the likelihood of dengue infection based on environmental and clinical parameters.

This system is designed for:

* Early dengue risk detection
* Healthcare data analysis
* Academic machine learning projects

---

## 🧠 Machine Learning Concept

The model is trained on dengue-related health and environmental datasets and performs **binary classification**:

* `0` → No Dengue Risk
* `1` → Dengue Detected

---

## 📁 Project Structure

```
.
├── dengue-prediction.py          # Flask backend API
├── models/
│   └── best_dengue_model.pkl     # Trained ML model
├── templates/
│   └── index.html                # Frontend UI
├── Notebook/
│   └── dengu.ipynb               # Data preprocessing & training
└── README.md
```

---

## 🚀 Features

* ⚡ Fast Flask REST API
* 🤖 Machine Learning-based prediction
* 🌐 Simple web interface
* 📊 JSON input/output support
* 🧪 Easy to test via Postman or CURL
* 🔬 Research-friendly architecture

---

## 📥 API Endpoint

### 🔹 POST `/predict`

#### Request Body (JSON)

```json
{
  "temperature": 30.5,
  "humidity": 80,
  "precipitation": 12.0,
  "ndvi": 0.45,
  "season": 2,
  "age": 24,
  "gender": 1,
  "location": 3,
  "fever_duration": 4,
  "platelet_count": 120000,
  "wbc_count": 5200,
  "hematocrit": 42.5,
  "rash": 0,
  "bleeding": 0
}
```

---

## 🧪 API Testing

### ▶️ Using cURL

```bash
curl -X POST http://localhost:5000/predict \
-H "Content-Type: application/json" \
-d '{
  "temperature": 30.5,
  "humidity": 80,
  "precipitation": 12.0,
  "ndvi": 0.45,
  "season": 2,
  "age": 24,
  "gender": 1,
  "location": 3,
  "fever_duration": 4,
  "platelet_count": 120000,
  "wbc_count": 5200,
  "hematocrit": 42.5,
  "rash": 0,
  "bleeding": 0
}'
```

---

### 📮 Postman Setup

* Method: `POST`
* URL: `http://localhost:5000/predict`
* Headers:

  * `Content-Type: application/json`
* Body: raw → JSON (use the sample above)

---

## ⚙️ Installation

### 1️⃣ Clone Repository

```bash
git clone https://github.com/your-username/dengue-prediction.git
cd dengue-prediction
```

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
```

### 3️⃣ Activate Environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux/Mac**

```bash
source venv/bin/activate
```

### 4️⃣ Install Dependencies

```bash
pip install flask joblib numpy
```

---

## ▶️ Run Project

```bash
python dengue-prediction.py
```

Then open:

```
http://localhost:5000/
```

---

## 🧪 Tech Stack

* Python 🐍
* Flask 🌐
* Scikit-learn 🤖
* NumPy 🔢
* Joblib 📦

---

## 📌 Future Improvements

* Add deep learning model (LSTM/CNN hybrid)
* Deploy on AWS / Render / Railway
* Add real-time weather API integration
* Improve UI dashboard
* Add patient history tracking

---

## 📜 License

This project is intended for **educational and research purposes only**.
