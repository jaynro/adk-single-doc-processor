import os
import json
import re
import google.generativeai as genai
from app.models.acord_models import ACORDFormData

class ExtractionAgent:
    def __init__(self, model_name: str = "gemini-2.0-flash-exp"):
        self.api_key = os.environ.get("GOOGLE_API_KEY")
        if not self.api_key:
            # This might be handled by the environment or default credentials
            print("Warning: GOOGLE_API_KEY environment variable not set.")
        else:
            genai.configure(api_key=self.api_key)
        
        self.model = genai.GenerativeModel(model_name)

    def extract(self, text_content: str, pdf_bytes: bytes = None) -> ACORDFormData:
        """
        Extracts ACORD form data using Gemini.
        Prioritizes PDF bytes for multimodal extraction.
        """
        
        prompt = """
        You are an expert AI assistant specializing in insurance document processing.
        Your task is to extract structured data from an ACORD 140 Property Section form.
        
        Please extract the following fields and return a JSON object compliant with the schema below.
        For each field, provide:
        - value: The extracted string value. If missing, use "".
        - confidence_score: A float between 0.0 and 1.0. If missing or uncertain, this must be <= 0.3.
        - reasoning: A brief explanation of where the value was found or why it is missing.

        Fields to extract:
        - agency_name
        - applicant_name
        - effective_date
        - expiration_date
        - locations: A list of location descriptions found in the document.
        
        Schema structure:
        {
          "agency_name": {"value": "...", "confidence_score": 0.95, "reasoning": "..."},
          "applicant_name": {"value": "...", "confidence_score": ..., "reasoning": ...},
          "effective_date": ...,
          "expiration_date": ...,
          "locations": [
             {"value": "Location 1 address...", "confidence_score": ..., "reasoning": ...},
             ...
          ]
        }
        
        Ensure the output is valid JSON. Do not include markdown formatting like ```json ... ``` unless necessary, but preferably just the raw JSON string.
        """

        contents = [prompt]
        
        if pdf_bytes:
            contents.append({
                "mime_type": "application/pdf",
                "data": pdf_bytes
            })
        else:
            contents.append(f"Document Text Content:\n{text_content}")

        generation_config = genai.types.GenerationConfig(
            response_mime_type="application/json"
        )
        
        try:
            response = self.model.generate_content(
                contents,
                generation_config=generation_config
            )
            
            raw_text = response.text
            
            # Basic cleanup if the model wraps in markdown
            if raw_text.strip().startswith("```json"):
                raw_text = raw_text.strip()[7:]
            if raw_text.strip().endswith("```"):
                raw_text = raw_text.strip()[:-3]
            
            # Validate against Pydantic model
            return ACORDFormData.model_validate_json(raw_text)

        except Exception as e:
            # Wrap or re-raise with context
            raise RuntimeError(f"Gemini extraction failed: {str(e)}") from e
