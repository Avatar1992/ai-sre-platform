def ingest_metrics(cpu, memory, latency) -> dict:
    return {
        "type": "metrics",
        "cpu": cpu,
        "memory": memory,
        "latency": latency
    }
