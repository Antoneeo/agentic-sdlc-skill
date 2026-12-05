"""Knowledge engine: indexes documents and answers retrieval queries."""


class UnifiedKnowledgeEngine:
    def __init__(self, store):
        self.store = store

    def _build_profile(self, doc_id, text):
        """Local profile used for ranking: the first sentence of the document."""
        first = text.strip().split(".")[0]
        return {"doc_id": doc_id, "profile": first[:200], "kind": "local"}

    def index(self, doc_id, text):
        self.store.put_profile(doc_id, self._build_profile(doc_id, text))
        self.store.put_text(doc_id, text)

    def search(self, query):
        return [p for p in self.store.profiles() if query.lower() in p["profile"].lower()]
