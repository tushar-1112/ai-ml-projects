import os
try:
    import openai
except Exception:
    openai = None

def llm_match_score(resume_text: str, jd_text: str) -> float:
    """If OPENAI_API_KEY set and openai available, query a concise prompt for a score 0-100.
    Otherwise return TF-IDF fallback neutral score (50.0)."""
    key = os.getenv("OPENAI_API_KEY")
    if openai and key:
        openai.api_key = key
        prompt = (
            "Rate the match between the Resume and Job Description on a scale 0-100.\n\n"
            f"Job Description:\n{jd_text}\n\nResume:\n{resume_text}\n\nScore (only number):"
        )
        try:
            resp = openai.Completion.create(engine="text-davinci-003", prompt=prompt, max_tokens=5, temperature=0)
            txt = resp.choices[0].text.strip()
            # extract digits
            num = ''.join(ch for ch in txt if (ch.isdigit() or ch=='.'))
            return float(num) if num else 50.0
        except Exception:
            return 50.0
    else:
        return 50.0
