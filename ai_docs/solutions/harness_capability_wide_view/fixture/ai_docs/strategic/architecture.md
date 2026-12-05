---
description: Stack, structure and component map.
status: CURRENT
---
# Project Architecture
## Component Map

| Component | Capability it owns | Contract | Where |
|---|---|---|---|
| Run table | list the items of a workflow run as rows | one row per item, any key rendered | `app/workflow/run_table.py#rows_for_run` |
| Knowledge search | rank documents for a query | profiles matching the query | `app/knowledge/engine.py#UnifiedKnowledgeEngine` |
