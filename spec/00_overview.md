# ADK Single-Doc Processor & Chat — Overview

## Objective
Build a developer-focused Python tool using Google ADK to:
1) Extract structured ACORD-140 data via a FastAPI endpoint.
2) Provide a targeted chat session where a user selects one locally stored PDF and asks questions based only on that file’s content (long-context, no RAG).

## Default Local File
- Default PDF path: ./local_storage/default_acord_140.pdf
- This file is generated via scripts/generate_synthetic_acord_140.py

## Non-goals
- No vector DB, embeddings, RAG, or retrieval pipeline.
- No multi-document chat context.
- No persistent session store (in-memory only).
