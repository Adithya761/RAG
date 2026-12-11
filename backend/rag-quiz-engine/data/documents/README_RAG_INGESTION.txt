RAG SOURCE PACK — OPERATING SYSTEMS + DBMS

Contents:
- 4 Operating Systems unit PDFs: Units I, II, III and V (the supplied OS syllabus did not include Unit IV).
- 4 DBMS unit PDFs: Units I–IV.

Design:
- One subject unit per PDF; concise section headings; explicit definitions, distinctions, procedures, examples and answer-key questions.
- The material is independently written and aligned to the syllabus supplied by the user. It is not a copy of the prescribed textbook.
- Question answer keys are included for evaluation and grounding. For student-facing question generation, retrieve question text and keep answer-key chunks separate or filter by section metadata.

Suggested ingestion metadata:
subject: operating_systems | dbms
unit: unit_i, unit_ii, unit_iii, unit_v
document_id: stable slug from filename
source_type: study_reference
section: heading text
page: PDF page number
chunk_index: integer within document
content_type: explanation | worked_example | question | answer_key

Chunking recommendation:
- Start with 450–650 tokens per chunk and 60–90 tokens overlap.
- Prefer section-aware chunking. Do not split a question from its answer if you intend to use the pair for evaluation; for student quiz generation, keep question and answer-key sections distinguishable.
- Use globally unique Chroma IDs such as "<document_id>:<chunk_index>".
- Store source_file, subject, unit, section, page, content_type and document_id as metadata.
- Use the same embedding model for indexing and querying.
- Re-ingest with stable IDs and delete/update by document_id to avoid stale chunks.

Quality note:
- These are syllabus-aligned original study notes and practice questions, not an authoritative replacement for the prescribed textbook. For exact textbook definitions, diagrams, algorithm variants or instructor-specific expectations, add the relevant textbook notes/PYQs as separate sources and preserve their provenance.
