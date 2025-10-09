# Assignment Generator & Evaluator

A small **production-oriented demo** showing how to build an **LLM-backed web service** using **LangChain** for orchestration and the **Groq API** for model inference.
This repository demonstrates clean integration of an LLM backend with **Flask**, a minimal frontend, and an optional **Hugging Face Transformers** fallback.

---

## 🚀 Overview

This project demonstrates:

* How to integrate **LLM-powered features** into a lightweight web service.
* **LangChain orchestration patterns** with a commercial inference backend (Groq).
* Focus on **reliability**, **maintainability**, and **environment-driven configuration**.
* A minimal design suitable for **prototyping or production-ready extensions**.

---

## 🧠 Key Technologies

* **Python 3.8+**
* **Flask** — REST API + minimal web UI
* **LangChain** — prompt and chain orchestration
* **Groq API Client** — primary inference backend
* *(Optional)* **Transformers / Torch** — local inference fallback
* **python-dotenv**, **requests**

---

## ⚙️ Quick Start

### 1. Clone & Setup

```bash
git clone https://github.com/yourusername/Assignment-Generator-Evaluator.git
cd Assignment-Generator-Evaluator
python -m venv .venv
source .venv/bin/activate   # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configure Environment

Create a `.env` file:

```
GROQ_API_KEY=<your_key>
GROQ_MODEL=<optional_model_id>
PORT=5000  # optional
```

### 3. Run

```bash
python app.py
```

Then open: **[http://localhost:5000/](http://localhost:5000/)**

---

## 📡 API Endpoints

### `POST /predict`

* **Body:**

  ```json
  {"text": "Your prompt here"}
  ```
* **Description:**
  Uses LangChain to format and forward prompts to **Groq** (or **Transformers** if configured).

### `GET /health`

* Liveness and readiness check.

---

## 🧪 Example Request

```bash
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{"text":"Summarize this for me."}'
```

---

## 🗂️ Project Structure

```
app.py               # Flask app integrating LangChain + Groq
requirements.txt     # Dependencies
templates/index.html # Minimal web UI
README.md            # Project documentation
```

---

## 💡 Development Notes

* Keep API keys **out of source control** — use `.env` or a secrets manager.
* Reuse client instances to reduce latency.
* If enabling local Transformers, monitor **memory** and **CPU** usage, and pin versions.

---
