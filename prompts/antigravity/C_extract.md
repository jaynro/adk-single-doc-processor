TASK C — Implement POST /extract with ADK multimodal extraction aligned to Pydantic models.

Models:
- FieldMetadata(value: str, confidence_score: float 0..1, reasoning: str)
- ACORDFormData nested lists
- PDFContent(filename, text_content, page_count, acord_data?, summary?, key_topics?)

Requirements:
- Request supports filename/file_id; default to ./local_storage/default_acord_140.pdf
- Load PDF bytes + extract text_content + page_count
- Use ADK agent/tool + Gemini multimodal to extract ACORDFormData
- Return PDFContent with acord_data populated
- Missing field policy: value "", confidence_score <= 0.3, reasoning explains missing
- Validate against Pydantic; invalid output => 422 with diagnostics

Acceptance:
- curl /extract returns Pydantic-valid PDFContent JSON
- confidence_score always in [0..1]
- No RAG/embeddings/vector DB
