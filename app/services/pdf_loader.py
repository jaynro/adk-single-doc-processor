import os
from pypdf import PdfReader
from fastapi import HTTPException

def load_pdf(source: str):
    """
    Loads a PDF from a local path.
    Returns:
        tuple: (pdf_bytes, text_content, page_count)
    """
    if not os.path.exists(source):
        raise HTTPException(status_code=404, detail=f"File not found: {source}")

    try:
        reader = PdfReader(source)
        page_count = len(reader.pages)
        text_content = ""
        for page in reader.pages:
            text = page.extract_text()
            if text:
                text_content += text + "\n"
        
        with open(source, "rb") as f:
            pdf_bytes = f.read()

        return pdf_bytes, text_content, page_count

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing PDF: {str(e)}")
