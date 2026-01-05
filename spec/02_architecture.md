# Architecture

## Components
- FastAPI server (app/main.py)
- PDF loader service (app/services/pdf_loader.py)
  - load_pdf_bytes(path) -> bytes
  - extract_pdf_text(path) -> str
  - get_page_count(path) -> int
- ADK agents (app/agents/)
  - extraction_agent.py: PDF bytes -> ACORDFormData (via Gemini multimodal)
  - chat_agent.py: uses injected text content + conversation history (in-memory)
- Session store (app/services/session_store.py)
  - in-memory dict keyed by session_id

## Data Models
- FieldMetadata(value: str, confidence_score: float, reasoning: str)
- ACORDFormData (nested: premises_information -> coverage_information list)
- PDFContent(filename, text_content, page_count, acord_data?, summary?, key_topics?)

## State Model
- In-memory session store holds:
  - selected_file_path
  - cached text_content
  - message history
- No persistence beyond process lifetime.
