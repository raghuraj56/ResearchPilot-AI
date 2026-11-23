# ResearchPilot AI

An evidence-grounded research assistant built as a practical Agentic AI engineering project.

## Project status

**Milestone 1 — Foundation:** Initial repository structure and validated research-plan schemas. Features are marked complete only after implementation and testing.

## Objective

Given a research question, ResearchPilot AI will progressively support:
1. Research question validation and planning.
2. Web search and source collection.
3. Evidence extraction and storage.
4. Claim-to-source verification.
5. Structured report generation with citations.
6. Automated evaluation and bounded agent execution.

## Initial architecture

```text
User query -> Input validation -> Research planner -> Validated research plan
                                                        |
                          Search -> Extraction -> Evidence -> Verification -> Report
```

## Technology

- Python 3.11+
- Pydantic v2 for validated data models
- OpenAI API for language-model calls
- pytest for automated tests
- LangGraph, FastAPI, SQLite and Streamlit will be introduced in later milestones.

## Repository structure

```text
ResearchPilot-AI/
├── README.md
├── requirements.txt
├── .gitignore
├── .env.example
├── app/config.py
└── core/schemas.py
```

## Setup

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Linux/macOS:

```bash
source .venv/bin/activate
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and add your OpenAI API key locally. Never commit the real `.env` file or expose API keys in notebooks, screenshots, logs or source code.

## Current implementation

- Pydantic schemas for research requests and research plans.
- Environment-based configuration with optional API-key loading.
- API-key validation is performed when an API-backed operation is requested, not when the package is imported.

## Development principles

- Validate inputs and model outputs.
- Treat retrieved web content as untrusted.
- Preserve source URLs and evidence provenance.
- Bound retries, tool calls, execution time and cost.
- Test failure cases as well as successful cases.
- Report measured evaluation results; do not invent performance claims.

## Roadmap

- [x] Repository foundation
- [x] Initial configuration and schemas
- [ ] Research planner implementation
- [ ] Planner unit tests
- [ ] Search and extraction
- [ ] Evidence storage and retrieval
- [ ] Agent orchestration
- [ ] Verification and guardrails
- [ ] Evaluation benchmark
- [ ] API and user interface
- [ ] Deployment

## License

No license has been added. Until a license is selected, assume no open-source reuse permission is granted.
