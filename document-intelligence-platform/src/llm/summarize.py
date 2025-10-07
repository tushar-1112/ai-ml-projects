import os
try:
    import openai
except Exception:
    openai = None

def summarize_text(text):
    key = os.getenv('OPENAI_API_KEY')
    if openai and key:
        openai.api_key = key
        prompt = f"Summarize concisely:\n{text[:2000]}"
        try:
            resp = openai.Completion.create(engine='text-davinci-003', prompt=prompt, max_tokens=150, temperature=0.2)
            return resp.choices[0].text.strip()
        except Exception:
            return 'OpenAI call failed'
    else:
        return 'Set OPENAI_API_KEY to enable summarization.'
