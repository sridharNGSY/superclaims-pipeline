from fastapi import APIRouter, UploadFile, File, Form
from app.services.pdf_service import extract_pages
from app.services.graph import run_claim_graph

router = APIRouter()

@router.post("/api/process")
async def process_claim(
    claim_id: str = Form(...),
    file: UploadFile = File(...)
):
    file_bytes = await file.read()

    pages = extract_pages(file_bytes)

    result = run_claim_graph(
        claim_id=claim_id,
        pages=pages
    )

    return result