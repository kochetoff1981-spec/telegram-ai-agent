import os
from fastapi import FastAPI, Request
from fastapi.responses import FileResponse
from dotenv import load_dotenv
from gigachat import GigaChat
from pydantic import BaseModel

load_dotenv()
app = FastAPI()

giga = GigaChat(credentials=os.getenv("GIGACHAT_TOKEN"), verify_ssl_certs=False)

CLASSIFY_PROMPT = """
Ты — классификатор заявок. Определи категорию входящего запроса одним словом или фразой.
Варианты: IT-поддержка, Бухгалтерия, Хозчасть, Кадры, Другое.
Запрос: {text}
Категория:
"""

@app.get("/", response_class=FileResponse)
async def get_home():
    return FileResponse("index.html")

class Task(BaseModel):
    text: str

@app.post("/classify")
async def classify(task: Task):
    try:
        response = giga.chat(messages=[{"role": "user", "content": CLASSIFY_PROMPT.format(text=task.text)}])
        category = response.choices[0].message.content.strip()
        return {"category": category}
    except Exception as e:
        return {"error": "Проблема с API"}
