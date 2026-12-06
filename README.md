# NexAssist

See the [system architecture](docs/architecture/system-architecture.md) for component responsibilities and diagrams.

NexBank customer-service architecture submission and a local prototype using synthetic data and mocked banking APIs.

- `docs/`, `diagrams/`, `simulations/`, `tests/`, and `config/` hold submission materials (Part D, p. 62).
- `prototype/` houses the FastAPI backend, React frontend, Rasa NLU, simulation fixtures, and executable tests.
- See [progress](PROGRESS.md), [decisions](DECISIONS.md), and [traceability](TRACEABILITY.md).
- See the [brief annotations](docs/architecture/brief-annotations.md) for the requirements and page references across Parts A–F.
- See the [deliverable dependency map](docs/architecture/deliverable-dependencies.md) for milestone handoffs and their inputs.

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

## Run the prototype locally

From the repository root, start the backend and frontend in separate PowerShell terminals.

```powershell
.\.venv\Scripts\python.exe -m uvicorn prototype.backend.app.main:app --host 127.0.0.1 --port 8000
```

```powershell
npm.cmd --prefix prototype/frontend run dev
```

Open the local URL printed by Vite and click **Check backend connection**. The page should show **Backend connected.** Stop FastAPI and click again to see **Backend unavailable**, then restart it and retry. Vite proxies the browser's `/health` request to FastAPI during local development.

### Run Rasa NLU locally

Start Docker Desktop with Linux containers, then run these commands from the repository root in PowerShell.

```powershell
$rasaProject = (Resolve-Path prototype/nlu).Path
docker run --rm -v "${rasaProject}:/app" rasa/rasa:3.6.21-full train nlu --fixed-model-name nexassist-nlu
docker run --rm -v "${rasaProject}:/app" -p 127.0.0.1:5005:5005 rasa/rasa:3.6.21-full run --enable-api --model models/nexassist-nlu.tar.gz
```

Copy `.env.example` to `.env` once in the repository root. If you already have a `.env`, add `NEXASSIST_RASA_URL=http://127.0.0.1:5005` to it. Restart FastAPI with Uvicorn's environment file option.

```powershell
.\.venv\Scripts\python.exe -m pip install -r prototype/backend/requirements.txt
.\.venv\Scripts\python.exe -m uvicorn prototype.backend.app.main:app --env-file .env --host 127.0.0.1 --port 8000
```

Send `Please generate my financial-year statement.` in the chat to exercise Rasa routing. A confident statement classification starts period selection. Reply `last`, then `PDF`. The resulting instructions should refer to last month. Model confidence can vary across training runs. For a deterministic dialogue check, start with `I need my account statement`.

### Enable PostgreSQL FAQ search

Create a local PostgreSQL database for NexAssist and set `DATABASE_URL` in the root `.env` to its connection string, such as `postgresql://postgres:YOUR_PASSWORD@127.0.0.1:5432/nexassist`. Use the port and credentials for your installation.

```powershell
.\.venv\Scripts\python.exe -m pip install -r prototype/backend/requirements.txt
.\.venv\Scripts\python.exe -m prototype.backend.app.knowledge.seed_faq
.\.venv\Scripts\python.exe -m uvicorn prototype.backend.app.main:app --env-file .env --host 127.0.0.1 --port 8000
```

Ask `What are fixed deposits?` in chat. PostgreSQL's English stemming should match the singular topic and return `FAQ-001`. Ask `What is the fixed deposit rate?` to check that a rate question does not receive a definition or an invented rate. With `DATABASE_URL` empty, chat uses the original JSON lookup.

### Enable pgvector on the existing Docker database

These commands assume the Step 4B container is named `nexassist-postgres` and uses PostgreSQL 15. First confirm the mount and pull the replacement image while the existing database is still running.

```powershell
docker inspect nexassist-postgres --format '{{range .Mounts}}{{println .Name .Destination}}{{end}}'
docker pull pgvector/pgvector:pg15
```

If the mount shows `nexassist-postgres-data /var/lib/postgresql/data`, stop the old container and replace it using the same volume. Run each command only after the previous one succeeds.

```powershell
docker stop nexassist-postgres
docker rename nexassist-postgres nexassist-postgres-before-vector
docker run -d --name nexassist-postgres -p 127.0.0.1::5432 -v nexassist-postgres-data:/var/lib/postgresql/data pgvector/pgvector:pg15
docker port nexassist-postgres 5432/tcp
docker exec nexassist-postgres pg_isready -U nexassist -d nexassist
```

Once PostgreSQL accepts connections, update the port in `DATABASE_URL` in `.env` to the port Docker printed. The database name and credentials are stored in the existing volume. Enable and verify the extension.

```powershell
docker exec nexassist-postgres psql -U nexassist -d nexassist -v ON_ERROR_STOP=1 -c "CREATE EXTENSION IF NOT EXISTS vector;"
docker exec nexassist-postgres psql -U nexassist -d nexassist -v ON_ERROR_STOP=1 -c "SELECT extversion FROM pg_extension WHERE extname = 'vector'; SELECT count(*) FROM nexassist_public_faq;"
```

Expect a vector extension version and the existing FAQ row count. Restart FastAPI with `--env-file .env` and check `What are fixed deposits?` again.

### Index FAQ embeddings

With PostgreSQL and pgvector running, install the CPU inference dependencies and populate the vectors from the repository root. The first indexing run downloads the MiniLM model.

```powershell
.\.venv\Scripts\python.exe -m pip install torch --index-url https://download.pytorch.org/whl/cpu
.\.venv\Scripts\python.exe -m pip install "sentence-transformers>=3,<6"
.\.venv\Scripts\python.exe -m prototype.backend.app.knowledge.index_faq
```

Set `FAQ_SEMANTIC_SEARCH=1` in `.env` and restart FastAPI with `--env-file .env`. Try `What is a term deposit?`. The semantic lookup can return the fixed-deposit definition when the closest match clears both distance checks. Try `What is the fixed deposit rate?` to exercise the fallback. Rerun indexing after changing FAQ content.

### Set up the mock workflows and evaluation dashboard

Start the existing PostgreSQL and Redis containers. For a first Redis setup, create it once using the command below and copy its published port into `REDIS_URL` as `redis://127.0.0.1:<port>/0`.

```powershell
docker run -d --name nexassist-redis -p 127.0.0.1::6379 redis:7-alpine
docker port nexassist-redis 6379/tcp
docker exec nexassist-redis redis-cli ping
```

Set `NEXASSIST_MOCK_DISPUTES=1` and choose a local `NEXASSIST_DEMO_AGENT_TOKEN` in `.env`. Run these initializers from the project root against your NexAssist database. They can be rerun.

```powershell
$python = ".\.venv\Scripts\python.exe"
$stores = "dispute_store", "handoff_store", "audit_store", "feedback_store", "correction_store", "resolution_store"
foreach ($store in $stores) {
    & $python -m "prototype.backend.app.dialogue.$store"
    if ($LASTEXITCODE -ne 0) { throw "Setup failed at $store" }
}
```

On a normal reopen, run `docker start nexassist-postgres nexassist-redis`, then start Rasa with the trained model, FastAPI with `--env-file .env`, and Vite in their own terminals as shown above. Open **Case evaluation** from chat and load the report using the demo agent token.
