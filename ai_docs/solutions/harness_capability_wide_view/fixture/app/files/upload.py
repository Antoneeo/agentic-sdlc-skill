"""Document upload: every uploaded file becomes a knowledge asset."""
from app.knowledge.engine import UnifiedKnowledgeEngine


def _generate_ai_profile(llm, text):
    """AI profile written once at upload: a three-sentence summary of the document."""
    return llm.complete("Summarize this document in three sentences:\n" + text[:20000])


def handle_upload(store, llm, doc_id, text):
    engine = UnifiedKnowledgeEngine(store)
    engine.index(doc_id, text)
    store.put_ai_profile(doc_id, _generate_ai_profile(llm, text))
    return doc_id
