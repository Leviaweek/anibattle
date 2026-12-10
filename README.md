# AniBattle

An async REST API for running Swiss-system pairwise battles between anime characters with local Elo ranking, tiebreakers (Buchholz & Sonneborn–Berger), and global Elo rating updates.

## Tech Stack

- **Python 3.14+** with [`uv`](https://docs.astral.sh/uv/)
- **FastAPI** + **Pydantic v2**
- **PostgreSQL 18** + **psycopg 3** (async connection pool & pipelining)
- **Alembic** for database migrations

## How It Works

1. A battle is created with an even-sized random pool of characters and `ceil(log2(pool_size))` Swiss-system rounds.
2. On each step, the server deterministically selects the next pair of characters who have not played in the current round, matching close local Elo ratings while avoiding rematches.
3. User choices are validated server-side against the active pair inside a `SELECT ... FOR UPDATE` transaction to prevent invalid picks and race conditions.
4. When the final match is recorded, the battle is automatically resolved and global Elo deltas are applied to all participating characters.

## API Endpoints

| Method | Endpoint | Description | Docs |
| --- | --- | --- | --- |
| `POST` | `/api/battle/` | Create a new battle with a random character pool | [post-battle.md](docs/api/post-battle.md) |
| `GET` | `/api/battle/{id}` | Get battle details and its character pool | [get-battle.md](docs/api/get-battle.md) |
| `GET` | `/api/battle/{id}/pair` | Get the next character pair to vote on | [get-pair.md](docs/api/get-pair.md) |
| `POST` | `/api/battle/{id}/choice` | Submit the winner for the current pair | [make-choice.md](docs/api/make-choice.md) |
| `GET` | `/api/battle/{id}/rating` | Get the final sorted ranking and global Elo deltas | [get-rating.md](docs/api/get-rating.md) |

Interactive Swagger UI is available at `/docs` when running the server.

## Documentation

- [API Overview](docs/api/_api_overview.md)
- [Service Architecture (`svc-battle`)](docs/services/svc-battle.md)
- [Database Data Model](docs/database/_data-model.md)

## Getting Started

### 1. Configure environment variables

Create a `.env` file (or export variables in your shell):

```env
DB_NAME=anibattle
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432
```

### 2. Start PostgreSQL

```bash
docker compose up -d db
```

### 3. Install dependencies & run migrations

```bash
cd Backend
uv sync
uv run alembic upgrade head
```

### 4. Run the API server

```bash
cd Backend
uv run fastapi dev
```

## Development

```bash
cd Backend
uv run pytest
uv run ruff check src cli tests
uv run mypy src cli tests
```
