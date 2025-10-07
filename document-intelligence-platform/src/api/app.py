from fastapi import FastAPI, UploadFile, File
from src.ocr.ocr_engine import ocr_image_bytes
from src.llm.summarize import summarize_text

app = FastAPI(title='Document Intelligence API')

@app.post('/extract/')
async def extract(file: UploadFile = File(...)):
    content = await file.read()
    text = ocr_image_bytes(content)
    summary = summarize_text(text)
    return {'text_excerpt': text[:500], 'summary': summary}
