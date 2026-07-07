from rag.ingest import ingest_pdf

db = ingest_pdf(
    "uploads/ml_notes.pdf"
)

print("PDF successfully ingested.")