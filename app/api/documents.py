from fastapi import APIRouter, UploadFile, File

from app.services.pdf.upload import save_pdf

router = APIRouter(
    prefix="/api/documents",
    tags=["Documents"]
)


@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...)
):
    return await save_pdf(file)