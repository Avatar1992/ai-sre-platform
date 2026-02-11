from datetime import datetime
from rich import print

# Signal ingestion
from signals.logs import ingest_logs
from signals.metrics import ingest_metrics
from signals.events import ingest_event

# Agents
from agents.incident_classifier import classify_incident
from agents.root_cause_agent import analyze_root_cause
from agents.impact_agent import analyze_impact

# Correlators
from correlator.time_series import correlate_events
from correlator.blast_radius import detect_blast_radius


def main():
    print("\n🚨 [bold red]AI SRE Platform – Incident Detection, RCA & Impact[/bold red]\n")

    # -------------------------------------------------
    # STEP 1: Ingest Signals
    # -------------------------------------------------
    logs = ingest_logs(
        "HTTP 502 errors increasing, pod restarted 3 times"
    )

    metrics = ingest_metrics(
        cpu="92%",
        memory="88%",
        latency="3.2s"
    )

    event_time = datetime.now()
    event = ingest_event(
        "deployment",
        "Deployed version v1.3.2 10 minutes ago"
    )

    signals = [logs, metrics, event]

    # -------------------------------------------------
    # STEP 2: Incident Detection
    # -------------------------------------------------
    incident_result = classify_incident(signals)

    print("\n🧠 [bold green]Incident Detection Result:[/bold green]\n")
    print(incident_result)

    # -------------------------------------------------
    # STEP 3: Time Correlation
    # -------------------------------------------------
    correlation = correlate_events(metrics, event_time)

    print("\n⏱️ [bold cyan]Time Correlation:[/bold cyan]\n")
    print(correlation)

    # -------------------------------------------------
    # STEP 4: Root Cause Analysis
    # -------------------------------------------------
    root_cause = analyze_root_cause(signals, correlation)

    print("\n🧩 [bold yellow]Root Cause Analysis:[/bold yellow]\n")
    print(root_cause)

    # -------------------------------------------------
    # STEP 5: Impact Analysis
    # -------------------------------------------------
    impact = analyze_impact(signals, root_cause)

    print("\n🌍 [bold magenta]Impact Analysis:[/bold magenta]\n")
    print(impact)

    # -------------------------------------------------
    # STEP 6: Blast Radius
    # -------------------------------------------------
    affected_services = [
        "api-service",
        "auth-service",
        "frontend"
    ]

    blast_radius = detect_blast_radius(affected_services)

    print("\n💥 [bold red]Blast Radius:[/bold red]\n")
    print(blast_radius)


if __name__ == "__main__":
    main()
