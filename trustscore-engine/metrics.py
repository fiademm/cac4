from prometheus_client import Counter, Histogram, start_http_server

# Prometheus metrics
evaluate_counter = Counter(
    'tse_evaluations_total',
    'Total number of trust score evaluations'
)
evaluate_latency = Histogram(
    'tse_evaluation_duration_seconds',
    'Latency of trust score evaluation in seconds'
)

def init_metrics():
    # Expose metrics on port 8001
    start_http_server(8001)

def record_score(score):
    evaluate_counter.inc()

def record_latency(duration):
    evaluate_latency.observe(duration)