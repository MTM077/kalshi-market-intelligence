# Kalshi Market Intelligence Bot

Real-time Kalshi prediction market monitoring and alerts. Detect price spikes, volume anomalies, and upcoming resolutions.

## Features

- **Live market monitoring** — poll Kalshi API every 60 seconds
- **Alert system** — Telegram notifications for:
  - Price moves >5% in 1 hour
  - Volume spikes (10x average)
  - Market resolutions coming up
  - New high-liquidity markets
- **Historical analysis** — track price trends over time
- **Market discovery** — find emerging opportunities
- **Backtesting** — test alert triggers against historical data

## Markets Monitored

- Political predictions (elections, policy)
- Sports outcomes (wins, point spreads)
- Economic indicators (inflation, unemployment, interest rates)
- Weather events
- Celebrity/media events

## Installation

```bash
pip install kalshi-intelligence
```

## Setup

```bash
export KALSHI_API_KEY=your_api_key
export TELEGRAM_BOT_TOKEN=your_bot_token
export TELEGRAM_CHAT_ID=your_chat_id
```

## Usage

### Start monitoring

```python
from kalshi_monitor import KalshiMonitor

monitor = KalshiMonitor(
    update_interval=60,  # seconds
    price_spike_threshold=0.05,  # 5%
    volume_spike_threshold=10,  # 10x
)

monitor.start()
```

### Custom alerts

```python
monitor.add_alert(
    market_id='inflation_march_2026',
    condition='price > 0.7',  # Price above 70%
    action='telegram'
)
```

### Get market data

```python
markets = monitor.get_trending_markets(limit=10)
market_data = monitor.get_market_detail('election_2026_winner')
```

## Alert Examples

**Price Spike Alert:**
```
🚨 PRICE SPIKE
Market: Federal Reserve Rate Hike (Mar 2026)
Previous: 38% → Current: 44% (+6%)
Volume: $2.3M → $5.8M (+150%)
Telegram: View on Kalshi
```

**Volume Anomaly:**
```
📈 VOLUME SURGE
Market: Trump Re-election
1h Volume: $18.4M (12x average)
Price: Stable at 52%
Liquidity: High
```

## API Reference

### KalshiMonitor

- `start()` — Begin monitoring
- `stop()` — Stop monitoring
- `get_trending_markets(limit)` — Top N markets by volume
- `get_market_detail(market_id)` — Full market data
- `add_alert(market_id, condition, action)` — Custom alert

### Market Data

```json
{
  "id": "inflation_march_2026",
  "title": "Will inflation exceed 4% in March 2026?",
  "current_price": 0.65,
  "volume_24h": 2400000,
  "liquidity": 580000,
  "resolution_date": "2026-04-01",
  "yes_contracts": 1200,
  "no_contracts": 800
}
```

## Performance

- API calls: <100ms average
- Alert latency: <5 seconds from price change
- Memory usage: ~50MB
- Uptime: >99.5%

## Disclaimer

This tool is for monitoring only. Not financial advice. Always do your own research before trading.

## License

MIT
