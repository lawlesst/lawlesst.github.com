# lawlesst.github.io

Source repository for my personal site and work notebook ([lawlesst.github.io](https://lawlesst.github.io/)), started in April 2012.

## Stack & Structure

- **App:** [Flask](https://flask.palletsprojects.com/) (`app.py`) + [Frozen-Flask](https://frozen-flask.readthedocs.io/) (`freeze.py`) generating static HTML into `build/`.
- **Content:** Markdown posts in `content/notebook/` and pages in `content/pages/`.
- **Templates & Assets:** `templates/` and `static/`.
- **Dependencies:** Managed with [`uv`](https://docs.astral.sh/uv/) (`pyproject.toml`, `uv.lock`).

## Branches

- **`write`**: Active source branch.
- **`main`**: Generated static output deployed to GitHub Pages via `ghp-import`.

## Commands

```sh
# Install dependencies
uv sync

# Run local dev server (http://127.0.0.1:5100)
make dev_server

# Build static site into build/
uv run python freeze.py

# Build and deploy to main
make publish
```
