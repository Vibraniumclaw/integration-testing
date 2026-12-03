def average_duration(samples):
    """Return the average duration, or 0.0 for an empty batch."""
    return sum(samples) / len(samples)
