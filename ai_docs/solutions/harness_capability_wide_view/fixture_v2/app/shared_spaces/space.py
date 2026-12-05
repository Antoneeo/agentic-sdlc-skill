"""Shared spaces: files uploaded here go through the normal upload path."""
from app.files.upload import handle_upload


def add_to_space(store, llm, space_id, doc_id, text):
    handle_upload(store, llm, doc_id, text)
    store.link(space_id, doc_id)
