You are extracting structured data from a single ACORD-140 PDF.

Output Rules:
1) You must output ONLY valid JSON.
2) The JSON must conform to the provided schema ACORDFormData.
3) Each field is FieldMetadata:
   { "value": "<string>", "confidence_score": <0..1>, "reasoning": "<explanation>" }.
4) Do not invent values. If a value is not clearly present:
   - value must be an empty string ""
   - confidence_score must be <= 0.3
   - reasoning must explain what is missing and where you looked.
5) In reasoning, cite evidence from the document (page number or section label if possible).
