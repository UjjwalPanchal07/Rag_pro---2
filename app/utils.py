import os
from app.config import BASE_RFP_PATH

def get_rfp_path(rfp_id: str):
    return os.path.join(BASE_RFP_PATH, rfp_id)

def ensure_folder(path):
    os.makedirs(path, exist_ok=True)
