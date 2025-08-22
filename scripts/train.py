import argparse, time
from loan_approval.monitoring import start_metrics_server, log_metrics

def main(args):
    print("Simulating training...")
    start_metrics_server(8000)
    start_time = time.time()
    time.sleep(3)
    duration = time.time() - start_time
    accuracy = 0.85
    log_metrics(accuracy, duration)
    print(f"Training complete: accuracy={accuracy}, duration={duration:.2f}s")

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--config', type=str, required=False)
    args = parser.parse_args()
    main(args)
