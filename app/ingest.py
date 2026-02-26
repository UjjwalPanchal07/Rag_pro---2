import faiss
import pickle
import os

from app.embeddings import EmbeddingModel
from app.parser import parse_excel
from app.utils import get_rfp_path, ensure_folder
from app.logger import logger

def ingest_excel(file_path: str, rfp_id: str):

    records = parse_excel(file_path)

    if not records:
        raise Exception("No valid rows found in Excel")

    questions = [r["question"] for r in records]

    model = EmbeddingModel()
    embeddings = model.embed(questions)

    dimension = embeddings.shape[1]
    index = faiss.IndexFlatIP(dimension)
    index.add(embeddings)

    metadata = {i: record for i, record in enumerate(records)}

    rfp_path = get_rfp_path(rfp_id)
    ensure_folder(rfp_path)

    index_path = os.path.join(rfp_path, "index.faiss")
    meta_path = os.path.join(rfp_path, "metadata.pkl")

    faiss.write_index(index, index_path)

    with open(meta_path, "wb") as f:
        pickle.dump(metadata, f)

    logger.info(f"{rfp_id} indexed successfully")

    return f"{rfp_id} indexed successfully"
