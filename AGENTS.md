# Mayan EDMS - Agent Development Guidelines

## Build/Test/Lint Commands

- **Single test**: `make test MODULE=mayan.apps.documents.tests.test_models.DocumentTestCase.test_method_name`
- **App tests**: `make test MODULE=mayan.apps.documents`
- **All tests**: `make test-all`
- **Coverage**: `make coverage-run && make coverage-html`
- **Lint**: `ruff check .` (configured in pyproject.toml)
- **Format**: `ruff format .`
- **Migrations check**: `make check-missing-migrations`
- **Build wheel**: `make uv-build-wheel` or `uv build --wheel`
- **Build sdist**: `make uv-build-sdist` or `uv build --sdist`
- **Build docs**: `cd docs && make html SPHINXBUILD="uv run sphinx-build"`
- **Dev environment**: `make dev-env` or `uv sync --group=dev --extra=postgres`

## Docker Development Environment

- **Build & run**: `make dev-run` (builds wheel, generates Dockerfile, builds image, runs containers)
- **Stop services**: `make dev-stop`
- **View logs**: `make dev-logs`
- **Just build**: `make dev-build` (builds without starting services)

## CI/CD

- **GitHub Actions**: Automated testing and building (no public releases)
- **Workflows**: `.github/workflows/test.yml`, `.github/workflows/build.yml`
- **Container Registry**: GitHub Container Registry (ghcr.io) for development builds
- **Build Artifacts**: Wheels and documentation artifacts retained for 7 days

## Code Style & Conventions

- **Import style**: Django standard - stdlib, third-party, local apps (with blank lines between)
- **Quotes**: Single quotes for strings (enforced by ruff)
- **Models**: Inherit from mixins first, then `models.Model`. Use verbose docstrings
- **Settings**: Use `setting_cluster.do_namespace_add()` pattern with help_text translations
- **Naming**: snake_case for functions/variables, PascalCase for classes
- **Translations**: Use `gettext_lazy as _` with `_(message='text')` format
- **Error handling**: Use Django's built-in exceptions, add verbose error messages
- **File organization**: Split large modules into packages (models/, views/, etc.)

## Project Structure

- Django 4.2.18 with PostgreSQL or SQLite backend
- Modular app architecture under `mayan/apps/`
- Uses UV for dependency management and wheel generation (modern build system)
- Celery for async tasks, Redis for caching
- All dependencies defined in `pyproject.toml` (PEP 518 compliant)
- **Supported databases**: PostgreSQL (production), SQLite (development/testing only)

