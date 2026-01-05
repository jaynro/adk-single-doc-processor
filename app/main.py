from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
import os
from dotenv import load_dotenv

load_dotenv(override=True)


from app.services.pdf_loader import load_pdf
from app.agents.extraction_agent import ExtractionAgent
from app.models.acord_models import PDFContent

app = FastAPI()

class ExtractRequest(BaseModel):
    filename: Optional[str] = "./local_storage/default_acord_140.pdf"
    file_id: Optional[str] = None

@app.get("/health")
async def health_check():
    return {"status": "ok"}

@app.post("/extract", response_model=PDFContent)
async def extract_acord(request: ExtractRequest):
    """
    Extracts ACORD 140 data from a PDF file.
    """
    target_file = request.filename
    if request.file_id:
        # Placeholder for file_id lookup logic
        pass

    if not target_file:
        # Fallback to default if somehow both are empty/null and default logic failed in Pydantic
        target_file = "./local_storage/default_acord_140.pdf" 

    # Verify formatting of the path to prevent traversal if exposed, 
    # but for local tool execution we assume standard paths.
    
    try:
        pdf_bytes, text_content, page_count = load_pdf(target_file)
        
        agent = ExtractionAgent()
        acord_data = agent.extract(text_content, pdf_bytes)
        
        return PDFContent(
            filename=target_file,
            text_content=text_content,
            page_count=page_count,
            acord_data=acord_data,
            summary="Extracted via Gemini 2.0 Flash Multimodal",
            key_topics=["Insurance", "ACORD 140", "Property"]
        )
            
    except HTTPException as he:
        raise he
    except Exception as e:
        raise HTTPException(status_code=422, detail=f"Extraction failed: {str(e)}")
