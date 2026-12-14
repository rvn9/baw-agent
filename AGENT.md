# AGENT.md

Guide for AI coding agents working in `baw_chatbot_helper`. Keep changes scoped, preserve existing data schemas, and verify with real commands before finishing.

---

## 1. Project Overview & Architecture

Early-stage Python/Jupyter RAG & chatbot helper repository for **Bengkel Maju Jaya Motor** (automotive/motorcycle workshop domain, Indonesian-language datasets).

### Repository Layout
- `rvng_exercise.ipynb` — Main notebook entry point; currently initializes environment variables, LLM/embedding constants, OpenRouter `OpenAI` client, and RAG configuration (`DB_NAME = "exercise_db"`, `collection_name = "docs"`, `KNOWLEDGE_BASE_PATH = Path("workshop-knowledge-base")`, `AVERAGE_CHUNK_SIZE = 500`).
- `utils/employee.py` — Data loader (`load_json_data`) and AI agent tool (`get_employee`, `GET_EMPLOYEES_TOOL`) backed by `data/json/employee.json`.
- `utils/product.py` — Data loader (`load_json_data`) and AI agent tool (`get_products`, `GET_PRODUCTS_TOOL`) backed by `data/json/product.json`.
- `data/json/employee.json` — Workshop metadata (`workshop_name`, `last_updated`) and `employees` records (`employee_id`, `name`, `date_of_birth`, `join_date`, `position`, `salary`, `initial_leave_quota`, `remaining_leave`, `employment_status`, `specialization`, `phone_number`, `domicile`).
- `data/json/product.json` — Workshop metadata (`workshop_name`, `last_updated`) and `products` inventory records (`product_code`, `product_name`, `category`, `brand`, `unit`, `qty`, `cost_price`, `last_selling_price`, `selling_price`, `location`, `description`).

### Data & Control Flow
1. `rvng_exercise.ipynb` loads `.env` via `load_dotenv(override=True)` and configures an OpenRouter client (`https://openrouter.ai/api/v1`) plus ChromaDB (`PersistentClient`) and LiteLLM imports.
2. Structured workshop data lives as static JSON in `data/json/` and is loaded via helpers and agent tools in `utils/` (`utils/employee.py`, `utils/product.py`).
3. `[TODO: clarify how workshop-knowledge-base/ documents, ChromaDB vector indexing, and utils/ JSON helpers integrate into the final chatbot/tool-calling loop and whether a standalone app/API entry point will replace or wrap rvng_exercise.ipynb]`

---

## 2. Tech Stack & Key Conventions

### Languages & Libraries (Observed in Repo)
- **Python**: Verified running on `Python 3.9.6` locally. Use Python 3.9-compatible typing (`typing.Dict`, `typing.Optional`, `typing.Union`, `typing.Any`) unless a higher minimum Python version is pinned.
- **Notebook**: Jupyter (`nbformat` 4.5) in `rvng_exercise.ipynb`.
- **Libraries imported in `rvng_exercise.ipynb`**: `openai`, `python-dotenv`, `pydantic`, `chromadb`, `tqdm`, `litellm`, `numpy`, `scikit-learn` (`TSNE`), `plotly` (`graph_objects`).
- **Vector Store**: ChromaDB (`PersistentClient`, configured DB name `exercise_db`, collection `docs`).
- **LLM / Embeddings Provider**: OpenRouter (`https://openrouter.ai/api/v1`), configured in `rvng_exercise.ipynb` with `MODEL = "nvidia/nemotron-3-ultra-550b-a55b:free"` and `embedding_model = "nvidia/nemotron-3.5-embed-8b:free"`.

### Conventions & Invariants
- Resolve default data file paths relative to `__file__` using `pathlib.Path` (as in `utils/employee.py` and `utils/product.py`) so helpers work regardless of the caller's working directory (notebook vs. CLI).
- Open JSON files explicitly with `encoding="utf-8"`.
- Preserve English field names (`employees`, `products`, etc.) and Indonesian data values in `data/json/employee.json` and `data/json/product.json` (IDR amounts, ISO dates).
- `[TODO: clarify target Python version, dependency manager/manifest (pyproject.toml or requirements.txt), and code formatter/linter/typechecker rules (e.g., ruff, black, mypy)]`

---

## 3. Local Setup & Verification

> Note: No package manifest (`requirements.txt`, `pyproject.toml`), lockfile, `.env.example`, or test suite exists in the repository yet.

### Setup
1. Ensure Python 3.9+ and Jupyter are available.
2. `[TODO: clarify exact dependency installation command once requirements.txt or pyproject.toml is added]` (current imports in `rvng_exercise.ipynb` require `openai`, `python-dotenv`, `pydantic`, `chromadb`, `tqdm`, `litellm`, `numpy`, `scikit-learn`, `plotly`, plus Jupyter to run the `.ipynb`).
3. Create a `.env` file in the repository root with `OPENROUTER_API_KEY` before running `rvng_exercise.ipynb`.
4. `[TODO: clarify where to obtain or generate the workshop-knowledge-base/ directory referenced by KNOWLEDGE_BASE_PATH in rvng_exercise.ipynb]`

### Verification Commands (Currently Available)
- Verify `utils.employee` and `utils.product`:
  ```bash
  python3 -c "from utils import employee, product; print(len(employee.get_employee()['employees']), product.get_products()['total'])"
  ```
- Verify JSON files parse cleanly:
  ```bash
  python3 -m json.tool data/json/employee.json > /dev/null && python3 -m json.tool data/json/product.json > /dev/null
  ```
- `[TODO: clarify unit/integration test commands (e.g., pytest), lint/typecheck commands, and notebook execution checks once configured]`

---

## 4. Coding Workflow & Boundaries

### Where Code Belongs
- **Data access & domain helpers**: `utils/` (e.g., `utils/employee.py`, `utils/product.py`). Add `utils/__init__.py` if converting to an explicit package.
- **Static workshop datasets**: `data/json/`.
- **Interactive RAG/LLM experiments**: `rvng_exercise.ipynb`.
- **Tests**: `[TODO: clarify tests/ directory layout and naming convention]`
- **API / UI / Chatbot application layer**: `[TODO: clarify where production chatbot UI or API endpoints should live]`

### Do / Do Not
- **Do** reuse `pathlib.Path(__file__).resolve().parent.parent` for project-relative file resolution in `utils/`.
- **Do** keep helper functions small, typed (Python 3.9 compatible), and documented with docstrings.
- **Do** validate JSON parsing and helper imports after editing `utils/` or `data/json/`.
- **Do Not** hardcode API keys or commit `.env` files or generated ChromaDB directories (`exercise_db/`) if not intended for version control (`[TODO: clarify .gitignore rules]`).
- **Do Not** alter keys or data types in `data/json/employee.json` or `data/json/product.json` without updating all consumers in `utils/` and `rvng_exercise.ipynb`.
- **Do Not** expose sensitive fields (`salary`, `phone_number`, `date_of_birth` in `employee.json`; `cost_price` in `product.json`) in public chatbot outputs without confirming access rules (`[TODO: clarify data-privacy/RBAC rules for employee salaries, PII, and product cost prices]`).
- **Do Not** add unapproved third-party dependencies or change `MODEL` / `embedding_model` defaults without documenting why.

### Required Checks Before Finishing a Task
1. Run `python3` import/smoke checks for any modified module in `utils/`.
2. Validate any modified JSON file under `data/json/` with `python3 -m json.tool`.
3. `[TODO: clarify required test, lint, and notebook-execution gates]`

---

## 5. Build, Release & Deployment

No build scripts, Dockerfiles, CI/CD pipelines, migration scripts, or deployment manifests exist in this repository.

- **Artifacts & Versioning**: `[TODO: clarify how artifacts (Python package, container image, or notebook export) are built and versioned]`
- **Environments (local / staging / production)**: `[TODO: clarify target environments and deployment commands/pipelines]`
- **Vector Store / Data Persistence**: `rvng_exercise.ipynb` configures `chromadb.PersistentClient` with `DB_NAME = "exercise_db"`. `[TODO: clarify how ChromaDB persistence, re-indexing, and schema/chunking updates are managed across environments]`
- **Health & Smoke Checks**: `[TODO: clarify health-check endpoints or post-deploy smoke tests]`
- **Guarded / High-Risk Actions**: Treat any future production deployment, ChromaDB index rebuild/deletion, OpenRouter model/endpoint change, or changes affecting employee PII / product pricing exposure as requiring explicit user confirmation first.

---

## 6. Environment Variables & Secrets

Documented in `rvng_exercise.ipynb` (loaded via `dotenv.load_dotenv(override=True)`):

| Variable | Purpose | Where Configured |
| --- | --- | --- |
| `OPENROUTER_API_KEY` | API key for OpenRouter (`https://openrouter.ai/api/v1`) used by `OpenAI(...)` (and potentially `litellm`) | Local `.env` (not tracked in repo); `[TODO: clarify staging/prod secret store and .env.example]` |

Never commit real secret values or print `OPENROUTER_API_KEY` in notebook cell outputs.

---

## 7. Troubleshooting & Gotchas

- **Missing `workshop-knowledge-base/` directory**: `rvng_exercise.ipynb` sets `KNOWLEDGE_BASE_PATH = Path("workshop-knowledge-base")`, which does not currently exist in the repository. Create/populate it or verify the path before running ingestion code.
- **Working directory mismatch**: Relative paths like `Path("workshop-knowledge-base")` or `"exercise_db"` depend on the notebook's working directory. Always launch Jupyter from the repository root, or anchor paths cleanly.
- **`utils/employee.py` and `utils/product.py` expose all raw fields**: `get_employee` and `get_products` return all JSON fields including salary/PII (`salary`, `phone_number`, `date_of_birth`) and cost price (`cost_price`) unless filtered by the caller.
- **No `tests/` or dependency lockfile**: Missing packages when running `rvng_exercise.ipynb` must be diagnosed against imports in cell 1 (`openai`, `python-dotenv`, `pydantic`, `chromadb`, `tqdm`, `litellm`, `numpy`, `scikit-learn`, `plotly`).
- **Python 3.9 compatibility**: The local `python3` binary is `3.9.6`. Using PEP 604 `X | Y` union syntax at runtime without `from __future__ import annotations` will raise `TypeError` — use `typing.Optional` / `typing.Union` instead.
- **Quick diagnostics**:
  - Check Python version: `python3 --version`
  - Check JSON validity: `python3 -m json.tool data/json/employee.json > /dev/null`
  - Check `OPENROUTER_API_KEY` loaded from `.env` (boolean only, never print value):
    ```bash
    python3 -c "import os; from dotenv import load_dotenv; load_dotenv(); print(bool(os.getenv('OPENROUTER_API_KEY')))"
    ```
