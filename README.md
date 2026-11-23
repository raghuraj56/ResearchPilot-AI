# ResearchPilot AI

An evidence-grounded research assistant built as a practical Agentic AI engineering project.

## Project status

**Milestone 1 — Foundation:** Repository setup, validated schemas, and an OpenAI-backed research planner with offline unit tests.

## Objective

Given a research question, ResearchPilot AI will progressively support:
1. Research question validation and planning.
2. Web search and source collection.
3. Evidence extraction and storage.
4. Claim-to-source verification.
5. Structured report generation with citations.
6. Automated evaluation and bounded agent execution.

## Architecture

```text
User query -> Input validation -> Research planner -> Validated research plan
                                                        |
                          Search -> Extraction -> Evidence -> Verification -> Report
```

## Technology

- Python 3.11+
- Pydantic v2 for validated data models
- OpenAI Python SDK (Responses API structured parsing)
- pytest for automated tests
- LangGraph, FastAPI, SQLite and Streamlit are planned for later milestones.

## Repository structure

```text
ResearchPilot-AI/
├── agents/
│   └── planner.py
├── app/
│   └── config.py
├── core/
│   └── schemas.py
├── tests/
│   ├── test_planner.py
│   └── test_schemas.py
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Setup

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate       # Linux/macOS
# .venv\\Scripts\\Activate.ps1  # Windows PowerShell
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and add your OpenAI API key locally. Never commit the real `.env` file or expose API keys in notebooks, screenshots, logs or source code.

## Run tests (no API key or network required)

```bash
python -m pytest -q
```

## Generate a research plan

From the repository root, after configuring `.env`:

```bash
python -c "from core.schemas import ResearchRequest; from agents.planner import generate_research_plan; print(generate_research_plan(ResearchRequest(query='How is generative AI changing clinical research workflows?', depth='standard')).model_dump_json(indent=2))"
```

This makes a real API request and may incur API charges. Unit tests use a fake client and do not call the API.

## Current implementation

- Pydantic schemas for research requests and research plans.
- Environment-based configuration with API-key validation at call time.
- Research planner using OpenAI structured output parsing.
- Dependency injection for deterministic, offline tests.

## Engineering constraints

- Validate inputs and model outputs.
- Treat retrieved web content as untrusted.
- Preserve source URLs and evidence provenance.
- Bound retries, tool calls, execution time and cost.
- Test failure cases as well as successful cases.
- Report measured evaluation results; do not invent performance claims.

## Roadmap

- [x] Repository foundation
- [x] Initial configuration and schemas
- [x] Research planner implementation
- [x] Planner unit tests
- [ ] Search and extraction
- [ ] Evidence storage and retrieval
- [ ] Agent orchestration
- [ ] Verification and guardrails
- [ ] Evaluation benchmark
- [ ] API and user interface
- [ ] Deployment

## License

No license has been added. Until a license is selected, assume no open-source reuse permission is granted.
