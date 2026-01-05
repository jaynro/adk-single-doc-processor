
# ADK Single-Doc Processor & Chat

A **developer-focused Python application** that uses **Google ADK (Gemini)** to:

1. **Extract structured ACORD-140 data** from a locally stored PDF via a FastAPI endpoint.
2. **Run a strictly grounded chat session** over a *single selected document* using long-context **context injection** (no RAG, no vector DB).

This project is designed to be **deterministic, testable, and resumable over multiple days**, with clear separation between **specs**, **prompts**, **agent execution**, and **confidence gates**.

---

## Requirements

* Python **3.10+**
* Google ADK access (Gemini)
* OS: macOS / Linux / WSL recommended

### Python dependencies

Installed via `requirements.txt`:
* fastapi & uvicorn
* pydantic
* reportlab
* google-adk
* pytest
* deepeval (for confidence gates)

---

## Setup

### 1. Clone & create virtual environment

```bash
git clone <repo-url>
cd adk-single-doc-processor

python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Environment variables

Create a `.env` file in the root directory:

```bash
GOOGLE_API_KEY=your_gemini_api_key
```

### 4. Generative Synthetic Data

Generate the default test PDF artifact:

```bash
python scripts/generate_synthetic_acord_140.py
```
*Creates `./local_storage/default_acord_140.pdf`*

---

## Running the API

Start the local server:

```bash
uvicorn app.main:app --reload
```

The server will be available at `http://localhost:8000`.
Health check:
```bash
curl http://localhost:8000/health
```

---

## Feature Usage

### 1. Extract ACORD-140 Data
Extracts structured data (Premises, Coverages, etc.) from the PDF.

**Endpoint**: `POST /extract`

```bash
curl -X POST http://localhost:8000/extract \
     -H "Content-Type: application/json" \
     -d '{"filename": "./local_storage/default_acord_140.pdf"}'
```

**Response Example:**
```json
{
  "acord_data": {
    "named_insured": { "value": "TechInnovate Solutions Inc.", "confidence_score": 0.95 },
    "premises_information": [ ... ]
  }
}
```

### 2. Chat with Document
Chat with the extraction context. Enforces strict grounding (no outside knowledge).

**Endpoint**: `POST /chat`

```bash
curl -X POST http://localhost:8000/chat \
     -H "Content-Type: application/json" \
     -d '{
           "message": "What renovations were done?",
           "filename": "./local_storage/default_acord_140.pdf"
         }'
```

**Refusal Example:**
If you ask a question not in the document (e.g., "Who is the US President?"), it returns:
`"I don't know based on the provided document."`

---

## Running Tests

This project uses **DeepEval** and **pytest** to ensure quality and prevent regressions.

### Run All Tests
```bash
pytest
```

### Test Suite Details

| Test File | Description |
|-----------|-------------|
| `tests/test_chat.py` | Basic API functionality tests (happy path, session continuity). |
| `tests/test_content_quality.py` | **Confidence Gates**: <br>1. **Extraction Accuracy**: Checks values against `high_confidence_expected.py`.<br>2. **Faithfulness**: Uses DeepEval to verify hallucinations are caught. |

### DeepEval Configuration
Tests use a custom `GeminiDeepEval` wrapper (`tests/deepeval_config.py`) to interface with Gemini 2.0 Flash.

---

## Project Structure

```
adk-single-doc-processor/
  spec/                     # Spec Kit – durable source of truth
  prompts/                  # Versioned prompts (ADK + Antigravity)
  app/                      # FastAPI app, agents, services, models
  scripts/                  # Synthetic ACORD PDF generator
  local_storage/            # Local PDFs (default input)
  tests/                    # DeepEval confidence gates
  PROJECT_STATUS.md         # Resume point across days
  README.md
```

## Intended Use Cases
* ACORD document automation
* Agentic AI evaluation patterns
* Hallucination-resistant chat systems
