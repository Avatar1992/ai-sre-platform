def ingest_event(event_type: str, description: str) -> dict:
    return {
        "type": "event",
        "event_type": event_type,
        "description": description
    }
