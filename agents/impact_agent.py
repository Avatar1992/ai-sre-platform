from core.llm import get_llm

def analyze_impact(signals: list, root_cause: str) -> str:
    llm = get_llm()

    prompt = f"""
You are an SRE performing incident impact analysis.

Based on the signals and root cause:
1. Affected users (percentage or scope)
2. Affected services
3. Business impact
4. Severity level (SEV-1 / SEV-2 / SEV-3)
5. Justification for severity

Signals:
{signals}

Root Cause Analysis:
{root_cause}
"""

    return llm.invoke(prompt)
