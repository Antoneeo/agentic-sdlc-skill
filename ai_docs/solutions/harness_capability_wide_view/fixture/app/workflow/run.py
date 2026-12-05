"""Workflow runs."""
from app.files.upload import handle_upload


class Run:
    def __init__(self, run_id, items):
        self.run_id = run_id
        self.items = items

    def add_file(self, store, llm, doc_id, text):
        handle_upload(store, llm, doc_id, text)
        self.items.append(doc_id)
