# Exchange Rate Agent 💱

A simple AI agent that answers questions about currency exchange rates using natural language. Ask questions in plain English and get insights from 30 years of historical data!

## What Can It Do?

- Find the best day to exchange currencies
- Analyze currency volatility
- Compare exchange rates across different periods
- Answer any question about 42 currency pairs from 1996 to 2025

## Quick Start

### 1. Install Dependencies

```bash
uv sync
```

### 2. Set Up Environment

Create a `.env` file with your API keys:

```bash
# Langfuse (for monitoring - optional)
LANGFUSE_PUBLIC_KEY=your_key_here
LANGFUSE_SECRET_KEY=your_key_here
LANGFUSE_HOST=your_host_here

# OpenRouter (for the AI model)
OPENROUTER_API_KEY=your_key_here
```

### 3. Run the App

**Option A: Chat Interface (Recommended for beginners)**

```bash
uv run streamlit run streamlit_app.py
```

Opens a friendly chat interface in your browser where you can ask questions naturally.

**Option B: Command Line Demo**

```bash
uv run python exchange_rate_agent.py
```

Runs 3 pre-configured demo queries.

## Example Questions

Try asking:
- "What's the best day to exchange HKD to JPY in 2025?"
- "Show me the most volatile EUR trading days"
- "Compare latest rates for JPY, HKD, and CNY"
- "When was GBP strongest against USD in 2024?"

## How It Works

1. You ask a question in natural language
2. The AI agent writes a SQL query to find the answer
3. DuckDB runs the query on the historical data
4. The agent explains the results in plain English

## Tech Stack

- **pydantic-ai**: AI agent framework
- **DuckDB**: Fast SQL database for analytics
- **Streamlit**: Web interface
- **Langfuse**: Observability (optional)
- **Gemini 2.5 Flash**: AI model via OpenRouter

## Dataset

- 42 currency pairs (JPY, EUR, GBP, HKD, CNY, and more)
- Daily data from 1996 to November 2025
- Open, close, high, low prices for each day
- All rates quoted against USD

## Project Structure

```
├── streamlit_app.py           # Web chat interface
├── exchange_rate_agent.py     # AI agent logic
├── datasets/
│   ├── exchange_rate.parquet  # Historical data
│   └── exchange_rate.md       # Currency pair reference
└── pyproject.toml             # Dependencies
```

## Tips for Beginners

- Start with the Streamlit interface - it's easier to use
- Try the example questions first to see what's possible
- The agent can handle complex queries like cross-currency calculations
- Check `datasets/exchange_rate.md` for the full list of available currencies

## Need Help?

The agent is designed to understand natural questions. Just ask what you want to know about exchange rates!

