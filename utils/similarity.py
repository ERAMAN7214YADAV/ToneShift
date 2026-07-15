from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Load the model once
model = SentenceTransformer("all-MiniLM-L6-v2")


def calculate_similarity(original, rewritten):
    """
    Calculate semantic similarity using sentence embeddings.
    """

    embeddings = model.encode([original, rewritten])

    similarity = cosine_similarity(
        [embeddings[0]],
        [embeddings[1]]
    )[0][0]

    return round(similarity * 100, 2)