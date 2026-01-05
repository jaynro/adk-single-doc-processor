from deepeval.models.base_model import DeepEvalBaseLLM
import google.generativeai as genai
import os

class GeminiDeepEval(DeepEvalBaseLLM):
    def __init__(self, model_name="gemini-2.0-flash-exp", *args, **kwargs):
        self.model_name = model_name
        self.api_key = os.environ.get("GOOGLE_API_KEY")
        if self.api_key:
            genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel(model_name)
        super().__init__(model_name, *args, **kwargs)

    def load_model(self):
        return self.model

    def generate(self, prompt: str) -> str:
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"Error generating content: {e}"

    async def a_generate(self, prompt: str) -> str:
        # Simple async wrapper since Gemini SDK doesn't always expose async easily in all versions, 
        # or we just block. DeepEval often awaits.
        return self.generate(prompt)

    def get_model_name(self):
        return self.model_name
