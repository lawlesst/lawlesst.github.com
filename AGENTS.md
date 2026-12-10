# AGENTS.md

Personal site and work notebook (`lawlesst.github.io`), maintained for over a decade. Tread lightly—preserve existing URLs, content formatting, and structure.

## Branches & Deployment

- **`write`**: Active source branch where all code, templates, and markdown content live.
- **`main`**: Deployment branch for GitHub Pages, populated by `ghp-import` from `build/`.
- Do not commit `build/` or `.venv/` to `write`. Only run `make publish` if explicitly asked to deploy.

## Tech Stack & Structure

- **App**: Flask (`app.py`) + Frozen-Flask (`freeze.py`) generating static HTML into `build/`.
- **Posts**: `content/notebook/*.md` -> `/notebook/<slug>.html`. `read_post()` in `app.py` expects `title:`, `date:`, and `slug:` on the first three lines, and supports `--include=<path>` to embed Python files.
- **Pages**: `content/pages/*.md` -> `/<slug>.html`. Unlinked pages (`projects`, `presentations`, `baseballdb`) are explicitly registered in `freeze.py`.
- **Templates & Assets**: `templates/` and `static/`.
- **Legacy files**: `settings.py`, `publish.sh` (references `master`), and `README.md` (mentions Pelican) are historical artifacts from an earlier Pelican setup.

## Commands (`uv`)

Dependencies are managed with `uv` (`pyproject.toml` and `uv.lock`).

- Sync environment: `uv sync`
- Run dev server: `make dev_server` (runs Flask on port `5100` with debug enabled)
- Build static site: `uv run python freeze.py`
- Publish site: `make publish`
