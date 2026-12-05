"""Document upload: every uploaded file becomes a knowledge asset."""
from app.knowledge.engine import UnifiedKnowledgeEngine
from app.files.storage import save_blob


def _generate_ai_profile(llm, text):
    """AI profile written once at upload: a three-sentence synopsis."""
    return llm.complete("Write a three-sentence synopsis of this document:\n" + text[:20000])


def handle_upload(store, llm, doc_id, text, blob=None):
    if blob is not None:
        save_blob(store, doc_id, blob)
    engine = UnifiedKnowledgeEngine(store)
    engine.index(doc_id, text)
    store.put_ai_profile(doc_id, _generate_ai_profile(llm, text))
    return doc_id
