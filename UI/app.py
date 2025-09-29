from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

app = FastAPI()

# Allow frontend connection
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # for dev; restrict later
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Input schema
class TranslateRequest(BaseModel):
    text: str
    target_lang: str

# Mock translator (replace with real model later)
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

if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=5000, reload=True)
