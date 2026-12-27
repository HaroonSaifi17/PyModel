def top_matches(scores, selected):
    """Return the five closest other rows, preserving order on ties."""
    others = (index for index in range(len(scores)) if index != selected)
    return sorted(others, key=scores.__getitem__, reverse=True)[:5]
