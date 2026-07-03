import uuid
from pathlib import Path

from fastapi import UploadFile, HTTPException

from app.services.rag.loader import load_pdf
from app.services.rag.splitter import split_documents


UPLOAD_DIR = Path("app/storage/uploads")


async def save_pdf(file: UploadFile):

    # Validate PDF
    if file.content_type != "application/pdf":
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed."
        )

    # Create upload directory
    UPLOAD_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    # Generate unique filename
    filename = f"{uuid.uuid4()}.pdf"

    filepath = UPLOAD_DIR / filename

    # Save file
    with open(filepath, "wb") as pdf:
        pdf.write(await file.read())

    # Load PDF
    documents = load_pdf(str(filepath))

    # Split into chunks
    chunks = split_documents(documents)

    return {
        "message": "PDF uploaded successfully.",
        "filename": filename,
        "pages": len(documents),
        "chunks": len(chunks)
    }


def get_all_documents():

    documents = []

    for file in UPLOAD_DIR.glob("*.pdf"):

        documents.append(
            {
                "filename": file.name,
                "size_kb": round(file.stat().st_size / 1024, 2)
            }
        )

    return documents


def delete_pdf(filename: str):

    filepath = UPLOAD_DIR / filename

    if not filepath.exists():
        raise HTTPException(
            status_code=404,
            detail="PDF not found."
        )

    filepath.unlink()

    return {
        "message": "PDF deleted successfully."
    }