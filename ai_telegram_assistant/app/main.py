
from fastapi import FastAPI
from pydantic import BaseModel
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import linear_kernel
import pandas as pd, os, json

app = FastAPI(title='AI Telegram Assistant (simple RAG)')

class Ask(BaseModel):
    text: str

KB_PATH = os.getenv('KB_PATH', '/app/kb.csv')

df = pd.read_csv(KB_PATH)
vectorizer = TfidfVectorizer(stop_words='english').fit(df['content'])
tfidf_matrix = vectorizer.transform(df['content'])

@app.post('/ask')
def ask(req: Ask):
    query = req.text
    q_vec = vectorizer.transform([query])
    cosine_similarities = linear_kernel(q_vec, tfidf_matrix).flatten()
    top_idx = cosine_similarities.argsort()[-3:][::-1]
    results = []
    for idx in top_idx:
        results.append({'id': int(df.iloc[idx]['id']), 'title': df.iloc[idx]['title'], 'content': df.iloc[idx]['content'], 'score': float(cosine_similarities[idx])})
    # simple reply composition
    reply = "Top results:\n"
    for r in results:
        reply += f"- {r['title']}: {r['content']}\n"
    return {'reply': reply, 'results': results}
