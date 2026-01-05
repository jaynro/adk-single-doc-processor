# API Contracts

## POST /extract
Request JSON:
{
  "file_id": "optional",
  "filename": "optional"
}

Resolution rules:
- If neither provided: use ./local_storage/default_acord_140.pdf
- If provided and not found: 404

Response JSON (PDFContent):
{
  "filename": "default_acord_140.pdf",
  "text_content": "...",
  "page_count": 1,
  "acord_data": { ...ACORDFormData... },
  "summary": null,
  "key_topics": null
}

Errors:
- 404: file not found
- 422: model output invalid / schema mismatch
- 500: unexpected failures
