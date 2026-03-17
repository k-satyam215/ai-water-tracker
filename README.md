# 💧 AI Water Tracker

AI Water Tracker is a simple AI-assisted hydration tracking application that allows users to log daily water intake, visualize hydration history, and receive basic AI-generated hydration feedback.

This project demonstrates integration of backend APIs, lightweight data persistence, and LLM-based feedback generation within a containerized full-stack Python application.

---

## 🚀 Features

* Log daily water intake
* View historical hydration data
* Receive AI-generated hydration suggestions
* Interactive Streamlit dashboard
* FastAPI backend services
* SQLite data storage
* Dockerized deployment setup

---

## 🧠 Project Purpose

The goal of this project is to explore how basic AI reasoning can be integrated into everyday utility applications such as health tracking tools.

It focuses on:

* Backend API design
* Simple agent-style AI feedback
* Data visualization
* Containerized application deployment

This is primarily an **engineering practice project**, not a medical or production-grade system.

---

## 🏗️ Architecture Overview

User
↓
Streamlit Dashboard (UI)
↓
FastAPI Backend
↓
AI Feedback Agent
↓
SQLite Database

---

## 🤖 AI Component

The hydration feedback system uses an LLM to generate simple contextual suggestions based on logged intake values.

This is intended as an experimentation layer rather than a validated health recommendation engine.

---

## ⚠️ Limitations

* No user authentication system
* No personalized hydration calculation
* No real health data integration
* SQLite not suitable for large-scale deployment
* AI feedback is generic and non-clinical

---

## 🔮 Possible Improvements

* Daily hydration goal tracking
* Reminder / notification system
* Weather-aware hydration logic
* Multi-user support
* PostgreSQL integration
* Better AI prompt engineering
* Mobile-friendly UI

---

## 🛠 Tech Stack

* Python
* FastAPI
* Streamlit
* SQLite
* LangChain
* Groq API
* Docker
* Pandas

---

## 📂 Project Structure

```
water-tracker/
│
├── src/
│   ├── agent.py
│   ├── database.py
│   ├── api.py
│   ├── dashboard.py
│   └── logger.py
│
├── Dockerfile
├── start.sh
├── requirements.txt
└── README.md
```

---

## ⚙️ Local Setup

```bash
git clone https://github.com/yourusername/ai-water-tracker.git
cd ai-water-tracker
pip install -r requirements.txt
```

Create `.env` file:

```bash
GROQ_API_KEY=your_api_key_here
```

Run backend:

```bash
uvicorn src.api:app --reload
```

Run dashboard:

```bash
streamlit run src/dashboard.py
```

---

## 🐳 Docker Setup

Build:

```bash
docker build -t water-ai .
```

Run:

```bash
docker run -p 8001:8000 -p 8501:8501 --env-file .env water-ai
```

---

## 📌 Note

This project is intended for learning and experimentation with AI-assisted application workflows.

It is not a medical or production-grade hydration monitoring solution.

---

## 👨‍💻 Author

Satyam Kumar

---
