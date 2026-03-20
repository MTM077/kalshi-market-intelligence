from src.monitor import KalshiMonitor

# Initialize monitor
monitor = KalshiMonitor(update_interval=60)

# Add market alerts
monitor.add_alert(
    market_id='inflation_march_2026',
    condition='price > 0.7',
    action='telegram'
)

monitor.add_alert(
    market_id='fed_rate_hike',
    condition='price_change > 0.05',
    action='telegram'
)

# Start monitoring
print("🚀 Starting Kalshi market monitor...")
monitor.start()
