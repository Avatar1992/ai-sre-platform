from core.llm import get_llm

def classify_incident(signals: list) -> str:
    llm = get_llm()

    prompt = f"""
You are a Site Reliability Engineer.

Given the following production signals (logs, metrics, events),
determine:
1. Is there an incident? (Yes/No)
2. Incident type (performance, availability, deployment, resource, security)
3. Confidence level (Low/Medium/High)
4. Short explanation

Signals:
{signals}
"""

    return llm.invoke(prompt)
