---
description: Consult before changing how uploaded files are stored, profiled or exposed to the knowledge engine.
status: CURRENT
source_kind: code
source: app/files, app/knowledge
---
# Guide: uploaded files and their profiles

## 1. Upload path
`app/files/upload.py::handle_upload` stores the text, indexes it in the knowledge
engine and writes the document's AI profile. Every file uploaded anywhere — chat,
shared spaces, workflow runs — goes through it.

## 2. Storage
Blobs: `app/files/storage.py`. Texts and profiles live in the store (`put_text`,
`put_profile`, `put_ai_profile`).

## 3. Retrieval
`UnifiedKnowledgeEngine.search` ranks on the local profile.

## 4. Profiles
### 4.0 Two producers
A document has two profiles:
- the **local profile** (`UnifiedKnowledgeEngine._build_profile`): the first sentence,
  cheap, used for ranking only;
- the **AI profile** (`app/files/upload.py::_generate_ai_profile`): a three-sentence
  synopsis written once at upload, stored with `put_ai_profile`. It is the document's
  description for every reader: the chat reads it with `describe_document`.
Never compile another synopsis of an uploaded document: read the AI profile.

### 4.1 Cost
The AI profile costs one model call per document, paid at upload; reading it is free.
