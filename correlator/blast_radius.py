def detect_blast_radius(services: list) -> dict:
    """
    Simple blast radius calculation.
    In real systems this comes from service dependency graphs.
    """

    radius = "Low"

    if len(services) >= 3:
        radius = "Medium"
    if len(services) >= 5:
        radius = "High"

    return {
        "affected_services": services,
        "blast_radius": radius
    }
