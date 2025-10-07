from fastapi import FastAPI, UploadFile, File, Form
from src.llm.match_engine import llm_match_score
from src.ml.rank_model import ml_rank_score
import tempfile, os

app = FastAPI(title="AI Resume Screener")

@app.post("/analyze/")
async def analyze_resume(resume: UploadFile = File(...), jd: str = Form(...)):
    content = await resume.read()
    # very simple text extraction: assume uploaded plain text file
    try:
        text = content.decode('utf-8')
    except:
        text = content.decode('latin-1', errors='ignore')
    llm_score = llm_match_score(text, jd)
    ml_score = ml_rank_score(text, jd)
    final = round((llm_score + ml_score) / 2, 2)
    return {"llm_score": llm_score, "ml_score": ml_score, "final_score": final}
