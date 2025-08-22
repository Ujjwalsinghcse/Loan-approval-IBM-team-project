from prometheus_client import start_http_server, Gauge

TRAIN_ACCURACY = Gauge('train_accuracy', 'Training accuracy of model')
TRAIN_DURATION = Gauge('train_duration_seconds', 'Duration of training in seconds')

def start_metrics_server(port=8000):
    start_http_server(port)
    print(f"Prometheus metrics exposed on http://localhost:{port}/metrics")

def log_metrics(accuracy, duration):
    TRAIN_ACCURACY.set(accuracy)
    TRAIN_DURATION.set(duration)
