from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from transformers import pipeline
import uvicorn

app = FastAPI()

# Allow frontend to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

stt_pipeline = pipeline("automatic-speech-recognition", model="openai/whisper-small")
class TranslateRequest(BaseModel):
    text: str
    target_lang: str

# Dummy translator
def fake_translate(text: str, lang: str):
    translations = {
        "fr": f"(French) {text}",
        "es": f"(Spanish) {text}",
        "sw": f"(Swahili) {text}",
        "en": f"(English) {text}"
    }
    return translations.get(lang, text)

@app.post("/translate")
def translate(req: TranslateRequest):
    translation = fake_translate(req.text, req.target_lang)
    return {"translation": translation}

@app.post("/transcribe")
async def transcribe(file: UploadFile = File(...)):
    audio_bytes = await file.read()
    result = stt_pipeline(audio_bytes)
    return {"text": result["text"]}

if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=5000)
    uvicorn.run("app:app", host="0.0.0.0", port=5000)
