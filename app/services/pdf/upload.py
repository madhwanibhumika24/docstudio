from pathlib import Path
from fastapi import UploadFile, HTTPException
import uuid

UPLOAD_DIR = Path("app/storage/uploads")


async def save_pdf(file: UploadFile):

    if file.content_type != "application/pdf":
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed."
        )

    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

    filename = f"{uuid.uuid4()}.pdf"

    filepath = UPLOAD_DIR / filename

    with open(filepath, "wb") as pdf:
        pdf.write(await file.read())

    return {
        "message": "PDF uploaded successfully.",
        "filename": filename
    }


def get_all_documents():

    documents = []

    for file in UPLOAD_DIR.glob("*.pdf"):

        documents.append({
            "filename": file.name,
            "size_kb": round(file.stat().st_size / 1024, 2)
        })

    return documents

def delete_pdf(filename: str):

    file_path = UPLOAD_DIR / filename

    if not file_path.exists():
        raise HTTPException(
            status_code=404,
            detail="PDF not found."
        )

    file_path.unlink()

    return {
        "message": "PDF deleted successfully."
    }