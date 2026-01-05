TASK A — Scaffold the repo and make FastAPI boot.

Deliverables:
- Create or update folder structure: app/, tests/, spec/, prompts/, scripts/, local_storage/
- app/main.py with FastAPI and GET /health => {"status":"ok"}
- requirements.txt with: fastapi, uvicorn, pydantic, reportlab, pytest, deepeval, google-adk
- README with run commands
- .gitignore includes local_storage/*.pdf

Acceptance:
- uvicorn app.main:app --reload works
- curl /health returns ok
