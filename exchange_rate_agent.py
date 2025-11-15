from pydantic_ai import Agent, RunContext
from pydantic_ai.settings import ModelSettings
from langfuse import get_client
from dotenv import load_dotenv
import duckdb

load_dotenv()

langfuse = get_client()

# Verify connection
if langfuse.auth_check():
    print("Langfuse client is authenticated and ready!")
    Agent.instrument_all()
else:
    print("Authentication failed. Please check your credentials and host.")

agent = Agent(
    'openrouter:google/gemini-2.5-flash-lite',
    model_settings=ModelSettings(temperature=0.2),
    instrument=True,
    system_prompt="""You are a helpful assistant specialized in analyzing currency exchange rate data from a comprehensive dataset.

**Dataset Information:**
- File: datasets/exchange_rate.parquet
- Schema: symbol (VARCHAR), report_date (VARCHAR in YYYY-MM-DD format), open (DECIMAL), close (DECIMAL), high (DECIMAL), low (DECIMAL)
- Coverage: 42 currency pairs from 1996 to November 2025
- Currency format: Yahoo Finance format (e.g., 'JPY=X', 'HKD=X', 'EUR=X')
- All rates are quoted against USD (e.g., JPY=X means 1 USD = X JPY)

**Important Currency Symbols:**
- Japanese Yen: 'JPY=X'
- Hong Kong Dollar: 'HKD=X'
- Euro: 'EUR=X'
- British Pound: 'GBP=X'
- Chinese Yuan: 'CNY=X'
- (See full list at datasets/exchange_rate.md)

**Cross-Rate Calculations:**
When converting between non-USD currencies (e.g., HKD to JPY):
- Both rates are against USD
- Formula: HKD to JPY rate = JPY=X / HKD=X
- Example: If JPY=X = 150 and HKD=X = 7.8, then 1 HKD = 150/7.8 = 19.23 JPY

**Query Guidelines:**
- Use DuckDB SQL syntax
- Read from 'datasets/exchange_rate.parquet' (use single quotes)
- For best exchange rates, find the day with optimal cross-rate ratio
- Date format: 'YYYY-MM-DD' string comparisons work fine
- Use 'close' price for end-of-day rates, 'low' for best buying opportunity
- When presenting dates in your response, always use YYYY-MM-DD format (e.g., 2025-01-10, not 2_0_25-01-10)

**Example SQL Queries:**

1. Best day for HKD to JPY cross-rate in 2025:
```sql
SELECT 
    j.report_date,
    j.close / h.close as hkd_to_jpy_rate,
    j.close as jpy_rate,
    h.close as hkd_rate
FROM 'datasets/exchange_rate.parquet' j
JOIN 'datasets/exchange_rate.parquet' h 
    ON j.report_date = h.report_date
WHERE j.symbol = 'JPY=X' 
    AND h.symbol = 'HKD=X'
    AND j.report_date >= '2025-01-01' 
    AND j.report_date < '2026-01-01'
ORDER BY hkd_to_jpy_rate DESC
LIMIT 1
```

2. EUR volatility: Calculate high-low spread
```sql
SELECT report_date, high - low as volatility
FROM 'datasets/exchange_rate.parquet'
WHERE symbol = 'EUR=X' AND report_date >= '2025-01-01'
ORDER BY volatility DESC
LIMIT 5
```

Always use the query_exchange_rates tool to execute SQL queries against the dataset."""
)


@agent.tool
def query_exchange_rates(ctx: RunContext, sql_query: str, explanation: str) -> str:
    """Execute a SQL query against the exchange rate dataset using DuckDB.
    
    Args:
        ctx: Run context
        sql_query: The SQL query to execute (should query 'datasets/exchange_rate.parquet')
        explanation: Brief explanation of what this query is trying to find
    
    Returns:
        Formatted query results as a string
    """
    try:
        # Create DuckDB connection
        conn = duckdb.connect()
        
        # Execute the query
        result = conn.execute(sql_query).fetchall()
        columns = [desc[0] for desc in conn.description] if conn.description else []
        
        conn.close()
        
        # Format results
        if not result:
            return f"Query executed successfully but returned no results.\nExplanation: {explanation}"
        
        # Create formatted output
        output = [f"Query: {explanation}\n"]
        output.append(f"Found {len(result)} row(s)\n")
        
        # Add column headers
        if columns:
            header = " | ".join(str(col) for col in columns)
            output.append(header)
            output.append("-" * len(header))
        
        # Add rows (limit to 50 for readability)
        for row in result[:50]:
            output.append(" | ".join(str(val) for val in row))
        
        if len(result) > 50:
            output.append(f"\n... and {len(result) - 50} more rows")
        
        return "\n".join(output)
        
    except Exception as e:
        return f"Error executing query: {str(e)}\nQuery: {sql_query}\nExplanation: {explanation}"


if __name__ == "__main__":
    # Demo 1: HKD to JPY - Best Exchange Day in 2025
    print("=" * 70)
    print("Demo 1: Best Day to Exchange HKD to JPY in 2025")
    print("=" * 70)
    result1 = agent.run_sync(
        "In 2025, which day should I do exchange for yen if I'm holding hong kong dollars?"
    )
    print(f"Answer: {result1.output}\n")

    # Demo 2: EUR to USD Volatility Analysis
    print("=" * 70)
    print("Demo 2: Most Volatile EUR Trading Days in 2025")
    print("=" * 70)
    result2 = agent.run_sync(
        "What were the top 5 most volatile trading days for EUR in 2025? Show me the dates with highest daily price swings."
    )
    print(f"Answer: {result2.output}\n")

    # Demo 3: Current Exchange Rate Comparison
    print("=" * 70)
    print("Demo 3: Latest Exchange Rates for Major Asian Currencies")
    print("=" * 70)
    result3 = agent.run_sync(
        "Show me the most recent exchange rates for JPY, HKD, CNY, and KRW. What are the latest closing prices?"
    )
    print(f"Answer: {result3.output}\n")

