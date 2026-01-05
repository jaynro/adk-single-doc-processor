Below is a **production-grade `README.md`**, fully aligned with your **latest structure, specs, prompts, Pydantic models, synthetic PDF generator, and DeepEval gates**.
You can copy this verbatim into your repo root.

---

# ADK Single-Doc Processor & Chat

A **developer-focused Python application** that uses **Google ADK (Gemini)** to:

1. **Extract structured ACORD-140 data** from a locally stored PDF via a FastAPI endpoint.
2. **Run a strictly grounded chat session** over a *single selected document* using long-context **context injection** (no RAG, no vector DB).

This project is designed to be **deterministic, testable, and resumable over multiple days**, with clear separation between **specs**, **prompts**, **agent execution**, and **confidence gates**.

---

## Core Principles

* **Single-document grounding only**
* **No RAG, no embeddings, no vector databases**
* **Confidence-aware extraction** (`confidence_score` + reasoning per field)
* **Strict refusal policy** for unsupported chat questions
* **Automated evaluation** with DeepEval (accuracy + hallucination)

---

## Repository Structure

```
adk-single-doc-processor/
  spec/                     # Spec Kit – durable source of truth
  prompts/                  # Versioned prompts (ADK + Antigravity)
  app/                      # FastAPI app, agents, services, models
  scripts/                  # Synthetic ACORD PDF generator
  local_storage/             # Local PDFs (default input)
  tests/                    # DeepEval confidence gates
  PROJECT_STATUS.md         # Resume point across days
  README.md
```

---

## Requirements

* Python **3.10+**
* Google ADK access (Gemini)
* OS: macOS / Linux / WSL recommended

### Python dependencies

Installed via `requirements.txt`:

* fastapi
* uvicorn
* pydantic
* reportlab
* google-adk
* pytest
* deepeval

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

Create `.env` from `.env.example`:

```bash
GOOGLE_API_KEY=your_gemini_api_key
```

---

## Generate the Synthetic ACORD-140 PDF

This project uses a **deterministic, searchable ACORD-140 PDF** generated with ReportLab.

### Generate default PDF

```bash
python scripts/generate_synthetic_acord_140.py
```

This creates:

```
./local_storage/default_acord_140.pdf
```

The PDF includes:

* Named insured
* Premises + building info
* Coverage rows (Building + BPP)
* Blanket summary
* Remarks section (used for chat + hallucination tests)

---

## Run the API

```bash
uvicorn app.main:app --reload
```

Health check:

```bash
curl http://localhost:8000/health
```

---

## API Usage

### POST `/extract`

Extract structured ACORD-140 data using **Gemini multimodal**.

#### Request

```json
{
  "filename": "default_acord_140.pdf"
}
```

If omitted, defaults to:

```
./local_storage/default_acord_140.pdf
```

#### Response (PDFContent)

```json
{
  "filename": "default_acord_140.pdf",
  "text_content": "...",
  "page_count": 1,
  "acord_data": {
    "named_insured": {
      "value": "TechInnovate Solutions Inc.",
      "confidence_score": 0.95,
      "reasoning": "Found in NAMED INSURED field..."
    },
    "premises_information": [ ... ]
  }
}
```

#### Missing field policy

* `value`: empty string `""`
* `confidence_score`: ≤ 0.3
* `reasoning`: explains absence

---

### POST `/chat`

Ask questions **only about the selected document**.

#### Request

```json
{
  "message": "What renovations were done in December 2025?"
}
```

#### Grounded answer

```json
{
  "answer": "The building was renovated to include energy-efficient HVAC in December 2025."
}
```

#### Hallucination refusal (exact)

```json
{
  "answer": "I don't know based on the provided document."
}
```

**This string is enforced by tests.**

---

## Confidence Gates (Tests)

All outputs are validated via **automated tests**.

### Run tests

```bash
pytest -q
```

### Test coverage

#### 1. High-confidence extraction accuracy

* Uses `default_acord_140.pdf`
* Expected values defined in:

  ```
  tests/fixtures/high_confidence_expected.py
  ```
* Validates:

  * Nested field correctness
  * Confidence thresholds
  * Monetary normalization
  * Non-empty reasoning

#### 2. Hallucination / Faithfulness

* Context = extracted PDF text
* Asks unanswerable question
* Asserts:

  * Exact refusal string
  * Passes DeepEval `FaithfulnessMetric`

---

## Prompts & Agent Execution

### ADK system prompts

```
prompts/adk/
  extraction_system.md
  chat_system.md
```

### Antigravity task prompts

```
prompts/antigravity/
  A_scaffold.md
  B_synthetic_pdf.md
  C_extract.md
  D_chat.md
  E_tests.md
```

These prompts are **versioned artifacts**, not transient chat input.

---

## Multi-Day Workflow (Recommended)

1. Check `PROJECT_STATUS.md`
2. Run `pytest`
3. Execute **one Antigravity task**
4. Commit
5. Update `PROJECT_STATUS.md`

This ensures:

* No loss of context
* Reproducible progress
* Clear resume points

---

## What This Project Explicitly Avoids

* ❌ Vector databases
* ❌ Embeddings
* ❌ RAG pipelines
* ❌ Multi-document chat
* ❌ Unverified or unscored extraction

---

## Intended Use Cases

* ACORD document automation
* Agentic AI evaluation patterns
* Multimodal extraction benchmarking
* Hallucination-resistant chat systems
* ADK + FastAPI reference architecture

---

## License / Usage

Internal / experimental use unless otherwise specified.
Designed as a **reference implementation**, not a production claims system.

---

## Next Logical Extensions (Optional)

* Low-confidence / partial ACORD generator
* Page-level citation enforcement
* Multiple premises stress tests
* Schema-driven extraction evaluation

---

If you want, I can also generate:

* A **Mermaid architecture diagram**
* A **curl-only demo script**
* A **CI YAML** that blocks merges if DeepEval fails
* A **second synthetic PDF** for partial/missing-data tests
