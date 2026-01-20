## Ticketing System

Ticketing system for student queries.

This project was generated from Cookiecutter Django and keeps its defaults for layout, tooling, and CI; everything you need to work on it is documented here so you do not need to read the Cookiecutter Django docs.

## Getting up and running locally

### Prerequisites

Install these on your machine:

- **Python**: the version in `.python-version`
- **uv**: see `https://docs.astral.sh/uv/getting-started/installation/`
- **PostgreSQL**: see `https://www.postgresql.org/download/`

### Initial setup

From your shell:

```bash
git clone git@github.com:Sakib25800/ticketing-system.git
cd ticketing-system

# Create the virtualenv + install dependencies from uv.lock
uv sync

# Install pre-commit hooks (runs linters/formatters on commit)
uv run pre-commit install
```

### Database setup

Create a local PostgreSQL database:

```bash
createdb --username=postgres ticketing_system
```

Set the environment variable so Django knows how to connect:

```bash
export DATABASE_URL=postgres://postgres:postgres@127.0.0.1:5432/ticketing_system
```

Alternatively, you can create an `.env` file in the project root with your env variables.

### Django migrations and runserver

Apply migrations:

```bash
uv run python manage.py migrate
```

Run the development server:

```bash
uv run python manage.py runserver 0.0.0.0:8000
```

Visit `http://127.0.0.1:8000/` in your browser.

### Creating users

- **Normal user**: Use the Sign Up form in the UI. The project simulates the verification email in the console; follow the printed verification URL to activate the account.
- **Superuser**:

```bash
uv run python manage.py createsuperuser
```

---

## Project structure

```text
ticketing_system/        # Django project root & apps
  users/                 # User model, forms, admin, views, API, tests
  templates/             # Base templates and page templates
  static/                # Static assets (CSS, JS, images)

config/                  # Django settings & URLs
  settings/
    base.py              # Base settings shared by all envs
    local.py             # Local development overrides
    production.py        # Production overrides
    test.py              # Test-specific overrides
  urls.py                # Root URLConf
  wsgi.py                # WSGI entrypoint

docs/                    # Sphinx documentation project
tests/                   # Top-level tests (e.g., helpers, scripts)

utility/                 # OS dependency install scripts / apt requirements
.github/                 # GitHub workflows and PR template
pyproject.toml           # Tooling configuration (ruff, coverage, etc.)
uv.lock                  # Locked dependencies for uv
manage.py                # Django management script
```

When you create a new app, it should live under `ticketing_system/` and be added to `LOCAL_APPS` in `config/settings/base.py`.

---

## Environment and settings

This project is configured largely via environment variables. The most important ones for local development:

- **`DJANGO_READ_DOT_ENV_FILE`**: when set to `True`, Django will read a `.env` file in the project root.
- **`DATABASE_URL`**: PostgreSQL connection string, e.g.
  `postgres://postgres:postgres@127.0.0.1:5432/ticketing_system`
- **`DJANGO_DEBUG`**: `True` in development, `False` in production.
- **`DJANGO_ACCOUNT_ALLOW_REGISTRATION`**: whether users can self-register via `django-allauth`.

Other email, logging, and third‑party settings follow Cookiecutter Django’s standard env-var layout and can be inspected in `config/settings/base.py`, `local.py`, and `production.py`.

---

## Tooling

### Ruff

This project uses **Ruff** as both:

- A **linter**: `ruff check`
- A **formatter**: `ruff format`

Configuration lives in `pyproject.toml` (see `tool.ruff.*`).
See the **Commands** section for how to run Ruff in this project.

### pre-commit

This repo includes a `.pre-commit-config.yaml` that runs a set of checks on staged files:

- Core pre-commit hooks (trailing whitespace, end-of-file fixer, JSON/TOML/XML/YAML validation, debug-statement detection, private-key detection, etc.)
- `django-upgrade` to automatically modernize Django code to the configured target version
- Ruff linter (`ruff-check`) and formatter (`ruff-format`)
- `djlint` for formatting and linting Django templates

---

## Testing

This project primarily uses **pytest** for tests, plus standard Django `manage.py test` if needed.
See the **Commands** section for how to run tests and coverage.

---

## Commands

```bash
# Run all pre-commit checks (formatting, linting, template checks, etc.)
uv run pre-commit run --all-files

# Format Python code with Ruff
uv run ruff format .

# Lint Python code with Ruff
uv run ruff check .

# Run static type checks with mypy
uv run mypy ticketing_system

# Apply database migrations
uv run python manage.py migrate

# Check for missing migrations (fails if model changes are not migrated)
uv run python manage.py makemigrations --check

# Start the Django development server
uv run python manage.py runserver 0.0.0.0:8000

# Run the full pytest suite
uv run pytest

# Run tests for a single Django app
uv run pytest ticketing_system/users

# Run tests with coverage and print a coverage report
uv run coverage run -m pytest
uv run coverage report

# Build and serve docs with live reload
uv run make -C docs livehtml
```

---

## Documentation

This project uses **Sphinx** for documentation, located in the `docs/` directory.

Use the Sphinx docs for anything that is **deeper than quick onboarding**, for example:

- High-level architecture and design decisions
- Detailed feature and API documentation (endpoints, request/response shapes, workflows)
- “How to…” guides (adding a new app, extending users, ticket lifecycle, roles/permissions, etc.)
- Operational notes (environments, settings, deployment considerations)

The `README.md` should stay as the **entry point** for new contributors; when a section starts to get long or very detailed, prefer to move that detail into `docs/` and link to it from the README.

See the **Commands** section for how to build and serve the docs with live reload.

---

## Email in development

If you need to test email flows in development, you can use **Mailpit**:

1. Download the Mailpit binary from `https://mailpit.axllent.org/docs/install/`.
2. Copy it to the project root.
3. Make it executable:

   ```bash
   chmod +x mailpit
   ```

4. Run it in another terminal:

   ```bash
   ./mailpit
   ```

5. Navigate to `http://127.0.0.1:8025/` to see incoming emails.

---

## References

- **Cookiecutter Django**: this project was initialised from `https://cookiecutter-django.readthedocs.io/en/latest/index.html` and uses its default patterns for settings, tooling, and layout.

---

## Generative AI

- `README.md`
  - Refined and reworded
- `.github/pull_request_template.md`
  - Added band requirements
