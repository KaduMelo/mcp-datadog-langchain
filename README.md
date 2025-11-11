# Project Requirements

- Python 3.8+
- langchain
- requests
- datadog-api-client
- python-dotenv

## Dependency Installation

```bash
# Create a virtual environment (recommended)
python -m venv .venv

# Activate the virtual environment
# On Linux/macOS:
source .venv/bin/activate
# On Windows:
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Objective

Proof of concept to connect via MCP to public Datadog, collect public logs, traces, and alerts, and apply intelligence using LangChain.

## How to Run

1. Configure environment variables if needed (`OPENAI_API_KEY`, `API_KEY`, `APP_KEY`, etc).  
   You can create a `.env` file in the project root with your keys.
2. Run the main script in `src/main.py`:

```bash
python src/main.py
```

## Notes

- For testing, public Datadog data will be used (https://app.datadoghq.com/demo/livetail).
- MCP will be simulated for PoC purposes.
