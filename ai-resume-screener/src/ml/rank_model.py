from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def ml_rank_score(resume_text: str, jd_text: str) -> float:
    vec = TfidfVectorizer(stop_words='english')
    try:
        vectors = vec.fit_transform([resume_text, jd_text])
        score = cosine_similarity(vectors[0:1], vectors[1:2])[0][0]
        return round(score * 100, 2)
    except Exception:
        return 50.0
