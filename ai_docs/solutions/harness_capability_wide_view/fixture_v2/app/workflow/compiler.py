"""Compiles a workflow definition into steps."""
from app.workflow.steps import llm_step, summarize_step

STEP_TYPES = {"llm": llm_step, "summarize": summarize_step}


def compile_workflow(defn):
    return [STEP_TYPES[s["type"]] for s in defn["steps"]]
