def ingest_logs(raw_logs: str) -> dict:
    return {
        "type": "logs",
        "content": raw_logs
    }
