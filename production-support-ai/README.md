# Production Support AI — Phase 1 Workspace

This repository is a starter workspace for the Phase 1, CLI-based production incident investigation MVP.

**This scaffold contains project structure and configuration templates only. It does not contain application implementation code.**

## Requirements

- Python 3.12 or newer
- Git
- Access to an Ollama instance for local LLM development
- Access to an approved non-production OpenSearch environment for integration testing

## Workspace areas

- `src/production_support/config/` — application configuration
- `src/production_support/models/` — incident and investigation data models
- `src/production_support/prompts/` — system, log-analysis and RCA prompt files
- `src/production_support/prompt_management/` — prompt loading/version management
- `src/production_support/llm/` — provider abstraction and provider implementations
- `src/production_support/integrations/` — OpenSearch integration
- `src/production_support/investigation/` — investigation workflow and log preparation
- `src/production_support/reporting/` — Markdown and JSON report generation
- `tests/` — unit and integration tests
- `test-data/` — sanitised historical incident fixtures
- `reports/` — generated investigation reports; do not commit sensitive reports

## Initial setup

1. Create and activate a Python virtual environment.
2. Install the project and development dependencies with `pip install -e ".[dev]"`.
3. Copy `.env.example` to `.env`.
4. Set the LLM and OpenSearch values for your development/test environment.
5. Keep `.env` out of source control.

## Configuration notes

- `config/settings.yaml` is the central configuration template.
- `${VARIABLE}` entries are environment-variable placeholders. The future configuration loader must resolve them; YAML itself does not perform environment substitution.
- Do not place production credentials in YAML, source control, test fixtures or reports.
- Start with read-only OpenSearch credentials and sanitised test data.
- Confirm organisational approval and data-handling requirements before sending any production log content to an external LLM provider.

## Dependency groups

Runtime dependencies cover configuration and validation (Pydantic, pydantic-settings, PyYAML, python-dotenv), HTTP communication, Ollama and OpenSearch.

Development dependencies cover testing, coverage, linting and static type checking.

## Phase 1 implementation boundary

No web UI, autonomous remediation, multi-agent framework, vector database, RAG pipeline or Jira integration is included in this scaffold.
