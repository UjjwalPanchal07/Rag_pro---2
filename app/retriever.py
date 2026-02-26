import faiss
import pickle
import os
import numpy as np

from sentence_transformers import CrossEncoder
from app.embeddings import EmbeddingModel
from app.config import (
    SIMILARITY_THRESHOLD,
    RERANK_THRESHOLD,
    TOP_K,
    CROSS_ENCODER_MODEL
)
from app.utils import get_rfp_path

embedding_model = EmbeddingModel()
cross_encoder = CrossEncoder(CROSS_ENCODER_MODEL)

def search_question(rfp_id: str, query: str):

    rfp_path = get_rfp_path(rfp_id)

    index_path = os.path.join(rfp_path, "index.faiss")
    meta_path = os.path.join(rfp_path, "metadata.pkl")

    if not os.path.exists(index_path):
        return {"answer": "RFP not found or not indexed."}

    index = faiss.read_index(index_path)

    with open(meta_path, "rb") as f:
        metadata = pickle.load(f)

    query_vector = embedding_model.embed([query])
    scores, indices = index.search(query_vector, TOP_K)

    candidates = []

    for score, idx in zip(scores[0], indices[0]):
        if score < SIMILARITY_THRESHOLD:
            continue

        record = metadata.get(idx)
        if record:
            candidates.append(record)

    if not candidates:
        return {"answer": "No answer found"}

    pairs = [(query, c["question"]) for c in candidates]
    rerank_scores = cross_encoder.predict(pairs)

    best_idx = int(np.argmax(rerank_scores))
    best_score = rerank_scores[best_idx]

    if best_score < RERANK_THRESHOLD:
        return {"answer": "No answer found"}

    best_match = candidates[best_idx]

    return {
        "rfp_id": rfp_id,
        "question_code": best_match["code"],
        "matched_question": best_match["question"],
        "answer": best_match["answer"],
        "confidence_score": float(best_score)
    }
