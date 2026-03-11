from fastapi import FastAPI
from models.models import ChatRequest
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

#Create instance Gemini client



app = FastAPI()


@app.get("/")
def read_root():
    return {"message": "Xin chào! API của bạn đã chạy thành công 🚀"}

@app.get("/username/{username}")
def get_username(username:str):
    return {"username": username}

@app.get("/search")
def search_something(keyword:str, limit:int = 5):
    return {"keyword": keyword, "limit": limit}

