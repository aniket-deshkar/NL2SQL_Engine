# Natural Language to SQL (NL2SQL) Engine

An intelligent database querying system that translates natural language questions into executable SQL queries, streamlining data analytics and extraction for non-technical stakeholders.

## Features

![NL2SQL Working Example](NL2SQL%20Screenshot.png)

- **Semantic Query Translation**: Uses a Large Language Model (configured globally) to map conversational English to complex SQL JOINs, aggregations, and filters.
- **Database Agnostic Foundation**: The core `database.py` logic can be extended to support various SQL dialects.
- **Robust Prompt Engineering**: The `generator.py` utilizes custom prompt templates infused with database schema context to ensure accurate query generation.
- **Audit Logging**: Comprehensive internal logging mechanism for observability and prompt iteration trace capture (`logger.py`).

## Getting Started

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Set up your `.env` to include your chosen LLM endpoint/keys.

Run the pipeline:
```bash
python main.py
```

*This project showcases prompt architecture, structural code mapping, and data extraction pipelines essential for enterprise AI tools.*
