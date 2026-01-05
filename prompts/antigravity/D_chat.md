TASK D — Implement POST /chat with strict context injection (no RAG).

Requirements:
- Request includes message + optional session_id + optional filename/file_id
- Default file: ./local_storage/default_acord_140.pdf
- Extract PDF text_content; inject into system prompt as the only knowledge source
- In-memory session store keyed by session_id with cached text_content + history
- Refusal must be exact:
  "I don't know based on the provided document."

Acceptance:
- Answerable question about REMARKS returns correct answer
- Unanswerable question returns exact refusal string
- No vector DB, no retrieval, no RAG
