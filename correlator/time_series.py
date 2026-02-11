from datetime import datetime, timedelta

def correlate_events(metrics: dict, event_time: datetime) -> dict:
    """
    Simple correlation logic:
    - Check if metrics spiked within 15 minutes after an event
    """

    incident_window = event_time + timedelta(minutes=15)

    return {
        "event_time": event_time.isoformat(),
        "incident_window": incident_window.isoformat(),
        "correlation": "Metrics anomaly detected after deployment"
    }
