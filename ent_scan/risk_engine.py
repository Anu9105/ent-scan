SEVERITY_ORDER = ["CRITICAL", "HIGH", "MEDIUM", "LOW"]

def prioritize(findings):
    return sorted(
        findings,
        key=lambda x: SEVERITY_ORDER.index(x["risk"])
    )
