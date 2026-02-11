from datetime import datetime


def generate_incident_report(incident, root_cause, impact):
    """
    Generates a structured incident report (text format)
    """

    report = f"""
===============================
        INCIDENT REPORT
===============================

Generated At:
{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

--------------------------------
INCIDENT SUMMARY
--------------------------------
{incident}

--------------------------------
ROOT CAUSE ANALYSIS
--------------------------------
{root_cause}

--------------------------------
IMPACT ASSESSMENT
--------------------------------
{impact}

--------------------------------
RECOMMENDED NEXT STEPS
--------------------------------
- Review monitoring thresholds
- Add deployment validation checks
- Perform capacity planning
- Improve alert correlation

--------------------------------
STATUS
--------------------------------
Incident analyzed. Awaiting remediation.

===============================
END OF REPORT
===============================
"""

    return report
