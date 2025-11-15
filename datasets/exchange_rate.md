# Exchange Rate Dataset

## Overview

This dataset contains historical currency exchange rate data from Yahoo Finance, tracking daily price movements for 42 different currency pairs against the US Dollar (USD).

**Dataset Statistics:**
- **Total Records:** 233,191 daily observations
- **Currency Pairs:** 42 unique symbols
- **Date Range:** October 30, 1996 to November 6, 2025 (29+ years)
- **File Format:** Apache Parquet
- **Source:** https://finance.yahoo.com/quote/${symbol}/chart

## Schema

| Column Name | Data Type | Description | Example |
|-------------|-----------|-------------|---------|
| `symbol` | VARCHAR | Currency pair ticker symbol (Yahoo Finance format) | `EUR=X`, `JPY=X` |
| `report_date` | VARCHAR | Trading date in YYYY-MM-DD format | `2025-11-06` |
| `open` | DECIMAL(38,2) | Opening exchange rate for the day | `0.85` |
| `close` | DECIMAL(38,2) | Closing exchange rate for the day | `0.86` |
| `high` | DECIMAL(38,2) | Highest exchange rate during the day | `0.87` |
| `low` | DECIMAL(38,2) | Lowest exchange rate during the day | `0.84` |

## Included Currency Pairs

The dataset covers 42 major world currencies:

**Americas:**
- 🇦🇷 ARS (Argentine Peso), 🇧🇷 BRL (Brazilian Real), 🇨🇦 CAD (Canadian Dollar)
- 🇨🇱 CLP (Chilean Peso), 🇨🇴 COP (Colombian Peso), 🇨🇷 CRC (Costa Rican Colón)
- 🇲🇽 MXN (Mexican Peso), 🇵🇪 PEN (Peruvian Sol), 🇺🇾 UYU (Uruguayan Peso)
- 🇧🇸 BSD (Bahamian Dollar), 🇧🇲 BMD (Bermudian Dollar), 🇰🇾 KYD (Cayman Islands Dollar)
- 🇵🇦 PAB (Panamanian Balboa), 🇦🇼 ANG (Netherlands Antillean Guilder)

**Europe:**
- 🇪🇺 EUR (Euro), 🇬🇧 GBP (British Pound), 🇨🇭 CHF (Swiss Franc)
- 🇩🇰 DKK (Danish Krone), 🇳🇴 NOK (Norwegian Krone), 🇸🇪 SEK (Swedish Krona)
- 🇹🇷 TRY (Turkish Lira), 🇬🇮 GIP (Gibraltar Pound)

**Asia-Pacific:**
- 🇨🇳 CNY (Chinese Yuan), 🇯🇵 JPY (Japanese Yen), 🇭🇰 HKD (Hong Kong Dollar)
- 🇮🇳 INR (Indian Rupee), 🇮🇩 IDR (Indonesian Rupiah), 🇰🇷 KRW (South Korean Won)
- 🇲🇾 MYR (Malaysian Ringgit), 🇵🇭 PHP (Philippine Peso), 🇸🇬 SGD (Singapore Dollar)
- 🇹🇭 THB (Thai Baht), 🇹🇼 TWD (New Taiwan Dollar), 🇻🇳 VND (Vietnamese Dong)
- 🇦🇺 AUD (Australian Dollar), 🇳🇿 NZD (New Zealand Dollar)

**Middle East & Central Asia:**
- 🇦🇪 AED (UAE Dirham), 🇮🇱 ILS (Israeli Shekel), 🇯🇴 JOD (Jordanian Dinar)
- 🇰🇿 KZT (Kazakhstani Tenge), 🇲🇴 MOP (Macanese Pataca)

**Africa:**
- 🇿🇦 ZAR (South African Rand)

## Sample Data

```
symbol   | report_date | open    | close   | high    | low
---------|-------------|---------|---------|---------|--------
EUR=X    | 2025-11-06  | 0.9250  | 0.9280  | 0.9300  | 0.9240
JPY=X    | 2025-11-06  | 149.50  | 150.25  | 150.80  | 149.20
GBP=X    | 2025-11-06  | 0.7720  | 0.7745  | 0.7760  | 0.7710
```

## Data Characteristics

### Coverage by Currency
- Most currencies have 5,000-7,500 daily observations
- JPY has the most historical data (7,526 records, starting 1996)
- GIP has limited data (only 14 records)

### Notable Exchange Rate Ranges
| Currency | Min Rate | Max Rate | Avg Rate | Notes |
|----------|----------|----------|----------|-------|
| EUR=X | 0.63 | 1.04 | 0.82 | Euro launch in 1999 |
| JPY=X | 75.75 | 161.62 | 113.13 | High volatility range |
| ARS=X | 1.00 | 1490.24 | 121.07 | Significant devaluation |
| CNY=X | 5.86 | 8.28 | 7.01 | Managed float regime |
| AED=X | 3.64 | 3.67 | 3.67 | USD-pegged currency |

## Usage Examples

### Query all EUR data for 2025
```sql
SELECT * FROM 'datasets/exchange_rate.parquet'
WHERE symbol = 'EUR=X' AND report_date >= '2025-01-01'
ORDER BY report_date;
```

### Calculate 30-day moving average
```sql
SELECT 
    symbol,
    report_date,
    close,
    AVG(close) OVER (
        PARTITION BY symbol 
        ORDER BY report_date 
        ROWS BETWEEN 29 PRECEDING AND CURRENT ROW
    ) as moving_avg_30d
FROM 'datasets/exchange_rate.parquet'
WHERE symbol = 'EUR=X';
```

### Find daily volatility (high-low spread)
```sql
SELECT 
    symbol,
    report_date,
    high - low as daily_volatility,
    (high - low) / low * 100 as volatility_pct
FROM 'datasets/exchange_rate.parquet'
WHERE report_date >= '2025-01-01'
ORDER BY volatility_pct DESC
LIMIT 10;
```

## Data Quality Notes

- **Stable Currencies:** Some pegged currencies (e.g., AED, HKD) show minimal variation
- **Missing Data:** Trading days only; weekends and holidays are typically excluded
- **Data Accuracy:** Rates reflect Yahoo Finance's reported values, which may differ slightly from official exchange rates
- **Historical Changes:** Some currencies underwent redenominations (e.g., Turkish Lira in 2005)

## References

- **Primary Source:** https://finance.yahoo.com/markets/currencies/
- **API Endpoint:** https://finance.yahoo.com/quote/${symbol}/chart
- **Update Frequency:** Daily (market days only)