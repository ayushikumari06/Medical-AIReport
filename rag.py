import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

# ------------------ KNOWLEDGE BASE ------------------
docs = [
    "Fever usually indicates infection.",
    "Cough can be caused by cold, flu, or asthma.",
    "Asthma patients should avoid dust and allergens.",
    "High blood pressure may lead to heart disease.",
    "Diabetes patients should control sugar intake.",
    "Fatigue can be due to stress or illness.",
    "Difficulty in breathing may indicate lung problems."
]

# ------------------ LOAD EMBEDDING MODEL ------------------
model = SentenceTransformer('all-MiniLM-L6-v2')

# ------------------ CREATE EMBEDDINGS ------------------
embeddings = model.encode(docs)

# ------------------ CREATE FAISS INDEX ------------------
dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)

index.add(np.array(embeddings))

# ------------------ RAG FUNCTION ------------------
def get_rag_answer(query):
    query_embedding = model.encode([query])

    D, I = index.search(np.array(query_embedding), k=1)

    result = docs[I[0][0] ]
    return result