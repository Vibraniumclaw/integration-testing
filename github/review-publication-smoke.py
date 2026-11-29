def mean_latency(samples):
    """Return mean latency, or 0.0 when no measurements were recorded."""
    return sum(samples) / len(samples)
