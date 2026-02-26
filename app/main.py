from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import shutil
import os

from app.ingest import ingest_excel
from app.retriever import search_question
from app.utils import get_rfp_path, ensure_folder

app = FastAPI(title="Enterprise Multi-RFP QA System")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/upload")
async def upload_excel(rfp_id: str, file: UploadFile = File(...)):

    try:
        if not file.filename.endswith(".xlsx"):
            raise HTTPException(status_code=400, detail="Only .xlsx allowed")

        rfp_path = get_rfp_path(rfp_id)
        ensure_folder(rfp_path)

        file_path = os.path.join(rfp_path, "original.xlsx")

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        message = ingest_excel(file_path, rfp_id)

        return {"message": message}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/ask")
async def ask_question(rfp_id: str, query: str):

    try:
        result = search_question(rfp_id, query)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
