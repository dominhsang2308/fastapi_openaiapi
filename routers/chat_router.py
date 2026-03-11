from fastapi import FastAPI
from models.models import ChatRequest
from services.ai_service import chat_with_ai

router = APIRouter()

