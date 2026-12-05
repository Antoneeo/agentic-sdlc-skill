"""Run summary: the totals shown at the bottom of a run."""


def run_summary(run):
    done = sum(1 for i in run.items if getattr(i, "status", "") == "done")
    return {"items": len(run.items), "done": done}
