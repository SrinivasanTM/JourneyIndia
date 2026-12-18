# 🇮🇳 Journey India
### AI-Powered Indian Tourist Place Recommendation System

## 📌 Project Overview

Journey India is an AI-powered tourism recommendation
system that combines Machine Learning and Large
Language Models (LLMs).

The application recommends tourist destinations
across India based on user preferences and generates
AI-powered descriptions of the recommended places.

## 🚀 Features

- Tourist place recommendations using KNN
- Dynamic Zone, State, City, and Place Type dropdowns
- AI-powered travel insights using a local LLM
- FastAPI backend
- Responsive HTML and CSS interface
- Personalized tourist destination suggestions

## 🛠️ Technologies Used

### Machine Learning
- Python
- Pandas
- Scikit-learn
- K-Nearest Neighbors (KNN)
- Joblib

### Generative AI
- Large Language Model (LLM)
- LM Studio
- OpenAI-compatible API

### Backend
- FastAPI
- Pydantic
- Jinja2

### Frontend
- HTML
- CSS
- JavaScript

### Package Management
- uv

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/Journey-India.git
```

### 2. Navigate to the Project

```bash
cd Journey-India
```

### 3. Install Dependencies

```bash
uv sync
```

### 4. Configure Environment Variables

Create a `.env` file based on `.env.example`.

For a local LM Studio setup:

```env
api_key=lm-studio
```

### 5. Start the Local LLM

Open LM Studio, load the configured language model,
and start the local API server.

### 6. Run FastAPI

```bash
uv run uvicorn api:app --reload
```

### 7. Open the Application

Visit:

http://127.0.0.1:8000

## 🧠 How It Works

1. User selects Zone, State, City, and Type of Place.
2. FastAPI receives and validates the input.
3. The ML preprocessing pipeline transforms the data.
4. KNN identifies similar tourist destinations.
5. Recommended place names are retrieved.
6. The local LLM generates travel descriptions.
7. Jinja2 displays the recommendations and AI insights.

## 🔐 Security

Environment variables are stored in `.env`.

The `.env` file is excluded from Git using `.gitignore`.

## 📌 Project Status

Core ML + LLM integration completed.