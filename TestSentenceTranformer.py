from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

sentences = [
    "How to fix high CPU usage?",
    "CPU utilization is very high."
]

embeddings = model.encode(sentences)

print(embeddings.shape)
