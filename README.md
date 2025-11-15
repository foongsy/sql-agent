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

## Architecture

The following diagram illustrates the Streamlit app's architecture and data flow:

```mermaid
flowchart TB
    User([👤 User]) -->|Asks question| UI[Streamlit Web Interface]
    
    UI -->|Stores in session| Session[Session State<br/>Chat History]
    UI -->|Sends query| Agent[Pydantic-AI Agent<br/>exchange_rate_agent.py]
    
    Agent -->|System prompt +<br/>user query| LLM[Gemini 2.5 Flash<br/>via OpenRouter]
    
    LLM -->|Decides to query data| Tool[query_exchange_rates<br/>Tool Function]
    Tool -->|Generates SQL| DuckDB[DuckDB Engine]
    
    DuckDB -->|Reads| Dataset[(Exchange Rate Dataset<br/>Parquet File<br/>42 currencies, 1996-2025)]
    
    DuckDB -->|Returns results| Tool
    Tool -->|Formatted data| LLM
    
    LLM -->|Natural language<br/>response| Agent
    Agent -->|Returns output| UI
    
    UI -->|Displays| User
    UI -->|Updates| Session
    
    Agent -.->|Optional monitoring| Langfuse[Langfuse<br/>Observability]
    
    style User fill:#e1f5ff
    style UI fill:#fff4e1
    style Agent fill:#ffe1f5
    style LLM fill:#f5e1ff
    style Tool fill:#e1ffe1
    style DuckDB fill:#ffe1e1
    style Dataset fill:#ffd700
    style Session fill:#f0f0f0
    style Langfuse fill:#e8e8e8,stroke-dasharray: 5 5
```

### Key Components

1. **Streamlit UI** (`streamlit_app.py`): Web-based chat interface with sidebar info and session management
2. **Pydantic-AI Agent** (`exchange_rate_agent.py`): Orchestrates the AI workflow with tool calling
3. **LLM (Gemini 2.5 Flash)**: Understands queries, generates SQL, and formats responses
4. **Query Tool**: Python function that executes SQL via DuckDB
5. **DuckDB**: In-memory SQL engine for fast analytics
6. **Parquet Dataset**: Columnar data format containing 30 years of exchange rates
7. **Langfuse** (Optional): Monitors agent performance and tracks usage

### Data Flow

1. User enters a question in the Streamlit chat interface
2. Question is passed to the pydantic-ai agent
3. Agent sends the question + system prompt to Gemini LLM
4. LLM analyzes the question and calls `query_exchange_rates` tool with generated SQL
5. Tool executes SQL query against the Parquet file using DuckDB
6. Query results are returned to the LLM
7. LLM formats the data into a natural language response
8. Response is displayed in the Streamlit UI and saved to session history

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

