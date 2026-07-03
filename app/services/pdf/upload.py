from fastapi import UploadFile, HTTPException
from pathlib import Path
import uuid

UPLOAD_DIR = Path("app/storage/uploads")


async def save_pdf(file: UploadFile):

    if file.content_type != "application/pdf":
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed."
        )

    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

    file_name = f"{uuid.uuid4()}.pdf"

    file_path = UPLOAD_DIR / file_name

    with open(file_path, "wb") as pdf:
        pdf.write(await file.read())

    return {
        "message": "PDF uploaded successfully.",
        "original_name": file.filename,
        "saved_name": file_name,
        "path": str(file_path)
    }