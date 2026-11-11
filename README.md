# NexAssist

NexBank customer-service architecture submission and a local prototype using synthetic data and mocked banking APIs.

- `docs/`, `diagrams/`, `simulations/`, `tests/`, and `config/` hold submission materials (Part D, p. 62).
- `prototype/` houses the FastAPI backend, React frontend, Rasa NLU, simulation fixtures, and executable tests.
- See [progress](PROGRESS.md), [decisions](DECISIONS.md), and [traceability](TRACEABILITY.md).

## Windows scaffold setup

From the repository root, use Python 3.12 and Node.js 22.12 or a newer supported LTS.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r prototype/backend/requirements.txt
npm.cmd --prefix prototype/frontend install
```

Run the scaffold smoke test from the repository root.

```powershell
.\.venv\Scripts\python.exe -m pytest
```

Run backend lint and formatting checks with `python -m ruff check .` and `python -m ruff format --check .` using the virtual environment interpreter. Run the frontend format check with `npm.cmd --prefix prototype/frontend run format:check`.
