# Natural Language to SQL Engine

Schema-aware NL2SQL project that converts plain-English business questions into executable SQL queries.

The goal of this project is to show how large language models can be combined with prompt engineering, schema context, and application logic to make structured data more accessible to non-technical users.

## Why this project

Many internal business teams need answers from relational databases but cannot write SQL themselves. This engine demonstrates a practical bridge between natural language and analytical querying.

## Key capabilities

![NL2SQL Working Example](NL2SQL%20Screenshot.png)

- Translate natural language questions into SQL
- Inject database schema context into prompts
- Support complex filters, joins, and aggregations
- Keep logs for debugging prompt behavior and query generation
- Separate configuration, database, generation, and logging concerns

## Tech stack

- Python
- LLM-based prompt generation
- SQL database integration
- Environment-based configuration
- JSON logging for traceability

## Repository structure

```text
main.py       Entry point for the query workflow
database.py   Database connection and execution logic
generator.py  Prompting and SQL generation
config.py     Environment and runtime configuration
logger.py     Logging and audit helpers
```

## How it works

1. A user asks a question in natural language.
2. The application gathers schema and table context.
3. The prompt layer generates a SQL query.
4. The query is executed against the target database.
5. Logs are stored for debugging and future prompt tuning.

## What this demonstrates

- Prompt design for structured tasks rather than open-ended chat
- AI-assisted query generation grounded in database context
- Clear modularization of config, generation, execution, and logging
- Practical thinking around auditability and developer observability

## Running locally

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

Create a `.env` file with the credentials and model settings required by your database and LLM provider before running the pipeline.

## Engineering strengths highlighted

- Applied AI for structured enterprise workflows
- Backend-style code organization over notebook-only experimentation
- Clear ownership boundaries between prompt logic and execution logic
- Useful foundation for analytics tooling, BI copilots, and internal data assistants

## Suggested next improvements

- Add query validation and safety checks before execution
- Add support for multiple SQL dialects
- Add tests with sample schemas and expected SQL outputs
- Add a small web interface or API layer for product-style usage
