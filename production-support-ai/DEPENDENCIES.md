# Dependency inventory

## Runtime

| Package | Purpose |
|---|---|
| pydantic | Typed data models and validation |
| pydantic-settings | Typed settings sourced from environment/configuration |
| PyYAML | Read YAML configuration |
| python-dotenv | Load local `.env` during development |
| httpx | HTTP client foundation and provider/API communication |
| ollama | Initial local Ollama provider integration |
| opensearch-py | OpenSearch client |

## Development

| Package | Purpose |
|---|---|
| pytest | Unit and integration test runner |
| pytest-cov | Test coverage |
| ruff | Linting and formatting checks |
| mypy | Static type checking |

## Intentionally excluded from Phase 1

LangGraph, CrewAI, vector databases, embedding libraries, FastAPI, Angular, Redis, Kafka and Kubernetes clients. Add them only when a later phase has a concrete requirement.
