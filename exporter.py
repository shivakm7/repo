"""Publishes SYNTHETIC server CPU readings as Prometheus metrics."""
import random
import time

from prometheus_client import Counter, Gauge, start_http_server

POWER = Gauge("server_cpu_percent", "Current CPU use", ["server"])
ANOMALIES = Counter("server_anomalies_total", "Readings above threshold", ["server"])
THRESHOLD = 90.0


def is_anomaly(cpu: float) -> bool:
    return cpu > THRESHOLD


def reading() -> float:
    return random.uniform(91, 100) if random.random() < 0.05 else random.uniform(5, 70)


def main():
    start_http_server(8000)
    while True:
        for server in ("s1", "s2", "s3"):
            cpu = reading()
            POWER.labels(server).set(cpu)
            if is_anomaly(cpu):
                ANOMALIES.labels(server).inc()
        time.sleep(5)


if __name__ == "__main__":
    main()
