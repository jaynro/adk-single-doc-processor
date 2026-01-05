# Acceptance Criteria

## Must Have
- scripts/generate_synthetic_acord_140.py generates ./local_storage/default_acord_140.pdf
- /extract returns PDFContent JSON validated by Pydantic
- Every field returns FieldMetadata with confidence_score in [0..1]
- /chat uses strict context injection and returns exact refusal string when unsupported
- pytest passes:
  - high-confidence extraction accuracy
  - chat refusal + faithfulness gate

## Must Not Have
- Any vector DB, embeddings, or RAG.
- Any invented answer when the doc does not support it.
