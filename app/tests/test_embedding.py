from sentence_transformers import SentenceTransformer

print("Loading model...")

model = SentenceTransformer(
    "BAAI/bge-base-en-v1.5"
)

print("Dimension:",
      model.get_sentence_embedding_dimension())

embedding = model.encode(
    "What is Article 21 of Constitution of India?"
)

print("Embedding Length:",
      len(embedding))