"""Binary storage for uploaded files."""


def save_blob(store, doc_id, blob):
    store.put_blob(doc_id, blob)


def load_blob(store, doc_id):
    return store.get_blob(doc_id)
