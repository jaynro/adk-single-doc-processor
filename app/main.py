from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
import os
from dotenv import load_dotenv

load_dotenv(override=True)


from app.services.pdf_loader import load_pdf
from app.agents.extraction_agent import ExtractionAgent
from app.models.acord_models import PDFContent
from app.models.chat_models import ChatRequest, ChatResponse
from app.services.session_store import SessionStore

app = FastAPI()

# Initialize Session Store
session_store = SessionStore()

# Ensure genai is configured
api_key = os.environ.get("GOOGLE_API_KEY")
if api_key:
    import google.generativeai as genai
    genai.configure(api_key=api_key)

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

@app.post("/chat", response_model=ChatResponse)
async def chat_with_doc(request: ChatRequest):
    """
    Chat with the PDF document. Strict context injection.
    """
    session_id = request.session_id
    target_file = request.filename or "./local_storage/default_acord_140.pdf"

    # 1. Handle Session
    session_data = None
    if session_id:
        session_data = session_store.get_session(session_id)
    
    text_content = ""
    
    if not session_data:
        # Create new session
        try:
            _, text_content, _ = load_pdf(target_file)
            session_id = session_store.create_session(text_content, target_file)
            session_data = session_store.get_session(session_id)
        except Exception as e:
            raise HTTPException(status_code=422, detail=f"Failed to load document: {str(e)}")
    else:
        # Check if user wants to switch context
        if request.filename and request.filename != session_data["filename"]:
             try:
                _, text_content, _ = load_pdf(request.filename)
                session_data["text_content"] = text_content
                session_data["filename"] = request.filename
                session_data["history"] = [] 
             except Exception as e:
                raise HTTPException(status_code=422, detail=f"Failed to load document: {str(e)}")
        
        text_content = session_data["text_content"]

    # 2. Build Prompt
    system_prompt = f"""You are a helpful assistant. You must answer the user's question adhering strictly to the provided document context and the conversation history.
If the answer cannot be found in the document text below or the chat history, you must reply EXACTLY with: "I don't know based on the provided document."
Do not use any outside knowledge.

Document Content:
{text_content}
"""

    history = session_data.get("history", [])
    
    chat_history = []
    for turn in history:
        role = "user" if turn["role"] == "user" else "model"
        chat_history.append({"role": role, "parts": [turn["content"]]})

    # 3. Call Gemini
    try:
        model = genai.GenerativeModel("gemini-2.0-flash-exp", system_instruction=system_prompt)
        chat = model.start_chat(history=chat_history)
        
        response = chat.send_message(request.message)
        response_text = response.text.strip()
        
        # 4. Update History
        session_store.update_history(session_id, "user", request.message)
        session_store.update_history(session_id, "model", response_text)

        return ChatResponse(response=response_text, session_id=session_id)

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Chat generation failed: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
