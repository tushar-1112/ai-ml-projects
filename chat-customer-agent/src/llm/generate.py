import os
try:
    import openai
except Exception:
    openai = None

def generate_answer(question, context=None):
    key = os.getenv('OPENAI_API_KEY')
    if openai and key:
        openai.api_key = key
        prompt = f"Answer concisely: {question}"
        try:
            resp = openai.Completion.create(engine='text-davinci-003', prompt=prompt, max_tokens=150, temperature=0.2)
            return resp.choices[0].text.strip()
        except Exception:
            return "(OpenAI call failed)" 
    else:
        # fallback deterministic reply
        return "This is a placeholder answer. Set OPENAI_API_KEY to enable LLM responses."
