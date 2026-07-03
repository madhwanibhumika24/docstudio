from app.services.rag.loader import load_pdf

docs = load_pdf("app/storage/uploads/YOUR_PDF_NAME.pdf")

print(len(docs))

print(docs[0].page_content[:500])

print(docs[0].metadata)