# Requirements

## Functional Requirements

### A) File Selection & Context Loading
- User provides `file_id` or `filename` in request.
- If not provided, use default already present at:
  ./local_storage/default_acord_140.pdf
- The app retrieves the PDF from the local path and feeds bytes/text directly to the ADK agent.
- Constraint: No vector database. "Knowledge Base" = active memory of the current chat session.

### B) Extraction Endpoint (POST /extract)
- ADK Tooling: Define an extraction tool that uses Gemini multimodal capabilities to "see" PDF structure.
- Output must populate ACORDFormData, nested under PDFContent.
- Confidence Scoring: Every extracted field returns FieldMetadata:
  - value: string
  - confidence_score: float in [0..1]
  - reasoning: string grounded in the PDF (page/section if feasible)
- Missing field policy:
  - value must be "" (empty string)
  - confidence_score must be <= 0.3
  - reasoning must explain what is missing and where it was searched

### C) Chat Endpoint (POST /chat) — Context Injection
- Uses ADK chat mode.
- On file selection, app extracts PDF text and prepends it to the system prompt.
- Agent must answer using ONLY the injected PDF text.
- If answer not explicitly supported, respond exactly:
  "I don't know based on the provided document."

### D) Testing with DeepEval (Confidence Gate)
- Accuracy: extracted outputs must match synthetic ground truth for key fields.
- Hallucination: unanswerable question must return exact refusal string.
- Use DeepEval FaithfulnessMetric with retrieval_context = injected PDF text.
