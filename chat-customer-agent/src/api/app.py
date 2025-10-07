from fastapi import FastAPI
from pydantic import BaseModel
from src.llm.generate import generate_answer

app = FastAPI(title="Chat Customer Agent")

class Query(BaseModel):
    question: str

@app.post('/chat/')
async def chat(q: Query):
    ans = generate_answer(q.question, context=[])
    return {'answer': ans}
