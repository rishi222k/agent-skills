---
name: book-note
description: Assemble or update a durable per-book LifeOS Markdown note from an ebook, reading conversations, highlights, vocabulary questions, and written captures. Route material into collapsible reading bindings, curated highlights, contextual vocabulary, synthesis, and sources without dumping transcripts or inventing personal correlations.
---

# Book Note

Build the canonical, readable note for one book. This skill is the document-level orchestrator; a reading binding is one section within the larger note, not the whole note.

Read [references/book-note-format.md](references/book-note-format.md) before designing or updating a book note.

When the sources contain passage-driven thought or discussion, read and follow the sibling [reading-bindings skill](../reading-bindings/SKILL.md) and its required references. Do not reproduce a weaker local version of that contract.

When the sources contain reader-captured vocabulary, read and follow the sibling [vocabulary-binding skill](../vocabulary-binding/SKILL.md). The book note records contextual occurrences; the shared vocabulary library owns the durable word pages.

## Source model

Gather the complete current sources before deciding the note's contents:

1. Exact ebook edition for quotations, sentence context, and locations.
2. Complete current reading conversations, paginated to the end.
3. Reader-written captures and later follow-up reflections.
4. Reader-supplied highlight exports or screenshots.
5. Vocabulary or dictionary conversations associated with the book.
6. Existing canonical book note and raw transcript.

Keep raw sources separate from the readable note. Preserve provenance in a sidecar or source section.

## Routing decisions

Route each source item by what it became, not by how it was captured.

- **Reading binding:** a passage generated interpretation, sustained discussion, disagreement, emotional response, personal correlation, or a thought that developed. Use the reading-bindings skill. Personal correlation is optional and evidence-dependent.
- **Highlight:** the reader deliberately marked a passage but did not develop it into a binding. Preserve the exact passage and add a quick, plain interpretation.
- **Vocabulary:** the reader asked about a word or phrase. Preserve the term, its meaning in this sentence, enough source context, and a locator.
- **Reading experience:** a whole-book reaction, expectation, resistance, or evaluation that is not bound to one passage.
- **Orientation only:** plot recap, location recovery, corrected misunderstanding, or conversational filler. Omit by default. Include only when it later became generative thought or the user explicitly wants a story map.
- **Connection:** a supported relationship to another book, LifeOS concept, or existing note. Never create a connection merely because two topics sound similar.

A passage can serve more than one role, but avoid duplicating its full text. If a highlight becomes part of a binding, retain it there and use the Highlights section only to group, briefly reference, or extend it.

## Highlight routing

Treat screenshots and exports as capture evidence, not quotation authority.

1. Inventory every explicit highlight so none disappears silently.
2. Locate and verify each selection in the exact ebook edition. Recover text truncated by the screenshot when the intended selection is clear.
3. Merge overlapping selections into one complete passage.
4. Route each verified highlight:
   - absorb it into an existing binding when it belongs to the same passage or developed theme;
   - group it with related highlights under one conceptual heading when several selections make one point;
   - keep it as an independent highlight when it stands alone; or
   - mark it unresolved when its exact wording or source cannot be verified.
5. Give highlight-only material a quick interpretation that states the plain meaning and why the detail matters. Do not inflate it into a full binding or invent personal significance.
6. Maintain a provenance inventory mapping every captured highlight to its final location.

## Vocabulary routing

Bind the book's contextual vocabulary into the shared LifeOS vocabulary library.

- Include words the reader explicitly asked to understand while reading the book.
- Give the plain meaning, the meaning in the book's sentence, a short verified context excerpt, and a stable location.
- Create or reuse the canonical page under `mind/vocabulary/` and link each vocabulary entry to it.
- Link each captured term from the book note's vocabulary section while preserving the section's wording and presentation. Do not add links throughout excerpts or prose merely for graph density, and do not alter the ebook or raw transcript.
- On the word page, add an explicit occurrence linking back to the book note and its relevant heading, with the book locator and contextual sense.
- Add the canonical word page to `mind/vocabulary.md` without duplicating the full entry there.
- Add pronunciation, origin, or a new example only when it was discussed or materially improves understanding.
- If a vocabulary conversation names a word but the sentence cannot be found in the edition, retain it only in an honest unresolved subsection; do not fabricate context.
- Follow the vocabulary-binding skill for lemma selection, aliases, duplicate prevention, and unresolved provenance.

## Document rules

- Use only sections supported by actual material. Do not create empty headings.
- In canonical Obsidian notes with inline titles enabled, use a reader-facing filename such as `The Alchemist.md` and omit a duplicate H1. Output/export copies outside Obsidian may retain the H1.
- Do not create a blank Markdown table header. If the metadata table has no separate column labels, make its first real row the header row.
- Keep every reading binding collapsed by default using the native Obsidian callout pattern in the format reference.
- Group highlights conceptually; never publish a chronological screenshot dump.
- Prefer scan-friendly tables for vocabulary and short thematic collections, but preserve longer prose where thought depth requires it.
- Keep interpretation plain, accurate, and easy to scan.
- Preserve meaningful uncertainty and mixed reactions to the book.
- Do not set reading status, alter the library index, or create cross-book LifeOS claims without source evidence and authorization.

## Completion audit

Before publishing:

- confirm the current conversation was read to its end;
- confirm every explicit highlight was routed or marked unresolved;
- confirm every quotation against the exact edition;
- confirm bindings pass the reading-bindings strength, accuracy, coherence, completeness, and fidelity gates;
- confirm vocabulary entries preserve sentence-level meaning;
- confirm vocabulary links resolve in both directions and the shared hub has no duplicate entry;
- confirm no source-derived personal claim was invented;
- confirm the note contains no transcript recap, duplicate passage dump, or empty section; and
- preserve or update the source record with book pages, conversation and turn IDs, screenshot paths, and unresolved items.
