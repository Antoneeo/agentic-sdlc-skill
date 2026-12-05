"""Tools the chat agent can call."""


def read_document_summary(store, doc_id):
    """Return the AI profile written at upload (the document's summary)."""
    return store.get_ai_profile(doc_id)
