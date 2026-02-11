from core.llm import get_llm

def analyze_root_cause(signals: list, correlation: dict) -> str:
    llm = get_llm()

    prompt = f"""
You are a Senior Site Reliability Engineer performing root cause analysis.

Inputs:
- Production signals
- Time correlation data

Determine:
1. Primary root cause
2. Contributing factors
3. Incident timeline
4. Confidence level

Signals:
{signals}

Correlation:
{correlation}
"""

    return llm.invoke(prompt)
