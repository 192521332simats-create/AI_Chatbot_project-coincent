from fastapi import FastAPI
from pydantic import BaseModel
import google.generativeai as genai

# 🔑 Put your real API key here
genai.configure(api_key="AIzaSyC-WWvVNHTx8z96iHyYeAPjOYX5tKq0YS4")

# FastAPI app (THIS NAME IS IMPORTANT)
app = FastAPI()

class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
async def chat(req: ChatRequest):
    model = genai.GenerativeModel("models/gemini-1.5-flash")
    response = model.generate_content(req.message)
    return {"reply": response.text}
