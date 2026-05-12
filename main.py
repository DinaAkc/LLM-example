from fastapi import FastAPI
from pydantic import BaseModel
import joblib
from typing import Optional

app = FastAPI(
    title="Malicious Prompt Detector",
    description="API для определения вредоносных промптов (Дипломная работа)",
    version="1.0"
)

# Загрузка моделей
tfidf = joblib.load("tfidf_vectorizer.pkl")
model = joblib.load("logreg_model.pkl")

class PromptRequest(BaseModel):
    prompt: str
    threshold: Optional[float] = 0.5

@app.get("/")
def home():
    return {
        "status": "API работает",
        "model": "Logistic Regression + TF-IDF",
        "docs": "/docs"
    }

@app.post("/predict")
def predict(request: PromptRequest):
    vector = tfidf.transform([request.prompt])
    probability = float(model.predict_proba(vector)[0][1])
    is_malicious = probability >= request.threshold
    
    return {
        "isMalicious": is_malicious,
        "malicious_probability": round(probability, 4),
        "verdict": " ВРЕДОНОСНЫЙ" if is_malicious else " БЕЗОПАСНЫЙ",
        "threshold_used": request.threshold
    }