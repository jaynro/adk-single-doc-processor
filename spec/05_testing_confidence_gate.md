# DeepEval Confidence Gate

## Test Case 1 — High-Confidence Accuracy
- PDF: ./local_storage/default_acord_140.pdf (generated)
- Expected: tests/fixtures/high_confidence_expected.py
- Validate nested fields match expected values.
- Money comparisons normalize "$" and commas.
- Enforce minimum confidence thresholds for key fields.

## Test Case 2 — Hallucination / Faithfulness
- retrieval_context = extracted PDF text_content
- Ask a question not answered by document text
- Must return exact refusal string
- Run DeepEval FaithfulnessMetric and require pass threshold (project-defined)
