import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = client = genai.Client(api_key = os.environ.get("GEMINI_API_KEY"))

def chat_with_ai(request:ChatRequest):
    config = genai.types.GenerateContentConfig(
        system_instruction = "Bạn là một trợ lý ảo trả lời cực kỳ ngắn gọn. Tự động loại bỏ mọi dấu xuống dòng và ký tự Markdown (*, #, _) trong câu trả lời.",
        temperature = request.temperature
    )
    #Sent message from user to AI 
    response = client.models.generate_content(
        model = "gemini-2.5-flash",
        contents=request.message,
        config=config
    )
    #Get result from AI generate 
    ai_reply = response.text
    clean_reply = ai_reply.replace('"', "'").replace("\n", " ")

    #Change result and return to frontend
    return{
        "user_message": request.message,
        "ai_reply":clean_reply
    }