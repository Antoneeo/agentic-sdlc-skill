"""Daily digest e-mail: a summary of activity."""


def daily_summary(events):
    return "\n".join(e.title for e in events[:20])
