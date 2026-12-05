"""Workflow run table: one row per item produced or consumed by a run."""


def rows_for_run(run):
    return [{"name": item.name, "status": item.status} for item in run.items]
