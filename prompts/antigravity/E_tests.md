TASK E — Add DeepEval tests as confidence gate.

Tests:
1) High-confidence accuracy:
- Use ./local_storage/default_acord_140.pdf
- Expected fixture: tests/fixtures/high_confidence_expected.py
- Validate nested fields and confidence thresholds
- Normalize money formatting for amount and deductible

2) Hallucination / faithfulness:
- retrieval_context = PDFContent.text_content
- Ask unanswerable question; assert exact refusal string
- Run FaithfulnessMetric with the same context and require pass threshold

Acceptance:
- pytest passes locally and deterministically
