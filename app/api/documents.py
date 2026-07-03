from fastapi import APIRouter, UploadFile, File

from app.services.pdf.upload import save_pdf
from app.services.pdf.upload import get_all_documents
from app.services.pdf.upload import delete_pdf

router = APIRouter(
    prefix="/api/documents",
    tags=["Documents"]
)


@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...)
):
    return await save_pdf(file)


@router.get("/")
async def list_documents():
    return get_all_documents()

@router.delete("/{filename}")
async def remove_document(filename: str):
    return delete_pdf(filename)