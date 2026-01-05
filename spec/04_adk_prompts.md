# ADK Prompting

## Extraction Prompt Rules
- Output must be valid JSON conforming to ACORDFormData.
- Each field uses FieldMetadata with confidence_score (0..1).
- Missing fields: value "", confidence_score <= 0.3, reasoning explains missing.
- Reasoning must be grounded in document evidence (page/section if feasible).

## Chat Prompt Rules
- Must answer using ONLY injected PDF text.
- If unsupported, respond exactly:
  "I don't know based on the provided document."
- No external knowledge, no guessing.
