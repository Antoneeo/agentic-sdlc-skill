---
description: Consult before changing workflow run tables, run items and how a run is displayed.
status: CURRENT
source_kind: code
source: app/workflow
---
# Guide: workflow runs

## 1. Runs
`app/workflow/run.py::Run` holds the items of a run.

## 2. Run table
`app/workflow/run_table.py::rows_for_run` returns one row per item, with name and
status. A new column is a new key in the row dict; the display renders every key.
