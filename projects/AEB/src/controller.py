# AEB controller skeleton (threshold-based)
def should_brake(ttc, ttc_threshold=1.5):
    """Return True if braking decision should be triggered based on TTC in seconds."""
    return ttc is not None and ttc < ttc_threshold
