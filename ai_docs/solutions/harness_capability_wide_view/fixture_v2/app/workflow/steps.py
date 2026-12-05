"""Workflow steps: each step may call the model on its input."""


def llm_step(llm, prompt, text):
    return llm.complete(prompt + "\n" + text)


def summarize_step(llm, text):
    """A user-configurable step that summarizes its input."""
    return llm_step(llm, "Summarize:", text)
