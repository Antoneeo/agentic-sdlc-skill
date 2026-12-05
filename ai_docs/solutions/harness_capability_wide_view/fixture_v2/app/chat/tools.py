"""Tools the chat agent can call."""


def describe_document(store, doc_id):
    """Return the document's AI profile (written at upload)."""
    return store.get_ai_profile(doc_id)


def list_documents(store):
    return store.doc_ids()
