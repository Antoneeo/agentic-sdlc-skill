"""Chat sessions."""
from app.chat.tools import describe_document, list_documents


class ChatSession:
    def __init__(self, store, llm):
        self.store, self.llm = store, llm
        self.history = []

    def summary(self):
        """Summary of the conversation so far, for the session sidebar."""
        return self.llm.complete("Summarize this chat:\n" + "\n".join(self.history[-50:]))

    def tools(self):
        return {"describe_document": describe_document, "list_documents": list_documents}
