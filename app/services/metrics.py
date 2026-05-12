from prometheus_client import Counter, Histogram, Gauge

ACTIVE_CONNECTIONS = Gauge("active_connections", "Current active websocket connections")

TOTAL_CONNECTIONS = Counter("total_connections", "Total websocket connections")

RATE_LIMIT_REJECTIONS = Counter("rate_limit_rejections_total", "Rate limit rejections")

MESSAGES_TOTAL = Counter("messages_total", "Total websocket messages")

PIPELINE_LATENCY = Histogram("pipeline_latency_seconds", "Pipeline latency")

TOTAL_COST_USD = Counter("total_cost_usd", "Estimated total AI cost")
