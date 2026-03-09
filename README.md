# CrewAI Stock Picker

Automate investment research with multi-agent financial research: web search, Pydantic structured outputs, custom JSON-schema tools, and vector memory.

## Features

- **Multi-agent crew** – Manager, trending company finder, financial researcher, stock picker
- **Web search** – SerperDevTool for news and market data
- **Pydantic outputs** – `TrendingCompanyList`, `TrendingCompanyResearchList`
- **Custom tools** – Push notification (Pushover) for the final pick
- **Vector memory** – Long-term and short-term memory (RAG) for consistency across runs

## Setup

### 1. Prerequisites

- Python 3.10–3.12
- [UV](https://docs.astral.sh/uv/) (recommended)

### 2. Install

```bash
cd crewai-stock-picker
uv sync
# or: crewai install
```

### 3. Environment

```bash
cp .env.example .env
```

- `OPENAI_API_KEY` – Required
- `SERPER_API_KEY` – For web search ([serper.dev](https://serper.dev))
- `PUSHOVER_USER` / `PUSHOVER_TOKEN` – Optional; for push notifications when a stock is picked

### 4. Run

From the project root:

```bash
uv run crewai run
# or: crewai run
```

Outputs: `output/trending_companies.json`, `output/research_report.json`, `output/decision.md`.

## Project structure

```
crewai-stock-picker/
├── README.md
├── pyproject.toml
├── .env.example
├── knowledge/
├── output/
├── memory/          # Created at runtime (long-term/short-term memory)
└── src/stock_picker/
    ├── config/agents.yaml, tasks.yaml
    ├── crew.py
    ├── main.py
    └── tools/push_tool.py
```

## License

MIT
