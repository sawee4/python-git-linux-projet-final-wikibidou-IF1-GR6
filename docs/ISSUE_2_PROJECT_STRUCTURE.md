# Issue #2 - Project Structure and Launch Script

## Objective

Create the initial MarketPulse project structure and provide a simple way to install dependencies, launch the Dash application, and run the first automated test.

## Project Structure

The project is organized as follows:

```text
.
├── docs/
│   ├── PROJECT_SCOPE.md
│   └── ISSUE_2_PROJECT_STRUCTURE.md
├── scripts/
│   └── run.sh
├── src/
│   ├── __init__.py
│   ├── data/
│   │   └── __init__.py
│   ├── analytics/
│   │   └── __init__.py
│   └── app/
│       ├── __init__.py
│       └── main.py
├── tests/
│   └── test_app.py
├── .gitignore
├── README.md
└── requirements.txt
```
## Dependencies

Dependencies are listed in `requirements.txt` with pinned versions:

- Dash 3.2.0
- pytest 8.4.2

## Git Ignore Configuration

The `.gitignore` file excludes unnecessary or sensitive files, including:

- Virtual environments (`.venv/`, `venv/`)
- Python cache files (`__pycache__/`, `*.py[cod]`)
- pytest cache (`.pytest_cache/`)
- Environment variables and secrets (`.env`)
- Editor configuration directories (`.vscode/`, `.idea/`)

## Application

The initial Dash application is located in `src/app/main.py`.

It provides a minimal MarketPulse page and starts a local development server.

## Launch Script

The `scripts/run.sh` script automates the initial setup:

1. Moves to the project root directory.
2. Creates a virtual environment if it does not exist.
3. Activates the virtual environment.
4. Installs the dependencies listed in `requirements.txt`.
5. Starts the Dash application.

Run the application from the project root:

```bash
./scripts/run.sh
```

The application is available locally at:

```text
http://127.0.0.1:8050/
```

## Automated Test

A first pytest test checks that the Dash application has a layout.

Run the test suite with:

```bash
python3 -m pytest -v
```

The test uses the local application and does not require an external financial data source.

## Scope

This issue covers the initial project structure, dependency configuration, launch script, minimal Dash application, and first automated test.

Financial data acquisition, date alignment, financial calculations, and dashboard interactions are handled by separate issues.
