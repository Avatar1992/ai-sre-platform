import streamlit as st
from datetime import datetime

# ================================
# Mock / Imported AI Functions
# ================================

def analyze_signals(metrics, logs):
    return {
        "error_rate": metrics.get("error_rate", 0),
        "latency": metrics.get("latency", 0),
        "logs": logs
    }

def analyze_correlation(signals):
    if signals["error_rate"] > 5 and signals["latency"] > 2000:
        return "High correlation between latency spike and error rate"
    return "Low correlation detected"

def analyze_root_cause(signals, correlation):
    if "High correlation" in correlation:
        return "Database connection pool exhaustion"
    return None

def analyze_impact(signals, root_cause):
    if root_cause:
        return f"Service degradation affecting ~{signals['error_rate']}% of users"
    return None

def generate_incident_report(incident_id, root_cause, impact, correlation):
    return f"""
INCIDENT REPORT
==============================

Incident ID   : {incident_id}
Generated At  : {datetime.utcnow()} UTC

SUMMARY
-------
Root Cause:
{root_cause}

Impact:
{impact}

Correlation Analysis:
{correlation}

RECOMMENDATIONS
---------------
1. Increase DB connection pool size
2. Add latency-based autoscaling
3. Improve monitoring on DB saturation

STATUS
------
Incident mitigated and under observation
"""

# ================================
# Streamlit UI
# ================================

st.set_page_config(page_title="AI SRE Platform", layout="wide")
st.title("🚨 AI-SRE Incident Dashboard")

st.header("📡 Input Signals")

error_rate = st.slider("Error Rate (%)", 0, 20, 8)
latency = st.slider("Latency (ms)", 100, 5000, 2500)
logs = st.text_area("Recent Logs", "DB timeout errors observed")

if st.button("Analyze Incident"):
    with st.spinner("Analyzing signals..."):
        signals = analyze_signals(
            metrics={"error_rate": error_rate, "latency": latency},
            logs=logs
        )

    with st.spinner("Finding correlations..."):
        correlation = analyze_correlation(signals)

    with st.spinner("Identifying root cause..."):
        root_cause = analyze_root_cause(signals, correlation) \
            or "Root cause not identified"

    with st.spinner("Assessing impact..."):
        impact = analyze_impact(signals, root_cause) \
            or "Impact assessment unavailable"

    with st.spinner("Generating incident report..."):
        report = generate_incident_report(
            incident_id="INC-2026-001",
            root_cause=root_cause,
            impact=impact,
            correlation=correlation
        )

    # ================================
    # Output
    # ================================
    st.success("Incident Analysis Completed")

    st.subheader("🧠 Root Cause")
    st.write(root_cause)

    st.subheader("📉 Impact")
    st.write(impact)

    st.subheader("🔗 Correlation")
    st.write(correlation)

    st.subheader("📄 Incident Report (PDF Ready)")
    st.text(report)

    st.download_button(
        label="⬇️ Download Incident Report (TXT → PDF)",
        data=report,
        file_name="incident_report.txt",
        mime="text/plain"
    )
