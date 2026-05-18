from fastapi import HTTPException, UploadFile, status
import fitz


async def extract_pdf_text(file: UploadFile) -> str:
    if file.content_type not in {"application/pdf", "application/octet-stream"}:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Upload a PDF resume.")

    content = await file.read()
    if len(content) > 8 * 1024 * 1024:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Resume PDF must be under 8 MB.")

    try:
        with fitz.open(stream=content, filetype="pdf") as document:
            text = "\n".join(page.get_text("text") for page in document)
    except Exception as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Could not read this PDF.") from exc

    normalized = " ".join(text.split())
    if len(normalized) < 80:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="The PDF text is too short. Try a text-based resume PDF.",
        )
    return normalized
