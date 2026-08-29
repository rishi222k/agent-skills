---
name: reading-bindings
description: Create excerpt-bound reading notes from an ebook and Rishi's reading discussions. Use when a book passage, highlight, or ChatGPT reading conversation should become exact excerpt, book-centered interpretation, and personal correlation notes; exclude plot-only recap and unsupported quotations.
---

# Reading Bindings

Create durable notes organized around passages that generated thought. The book is the textual authority; Rishi's messages are the authority for personal meaning. The conversation is source material, not the shape of the final note.

## Binding contract

Every retained item has two required visible layers and one evidence-dependent layer:

1. **Excerpt** - the complete exact passage from the supplied edition that generated the thought, with a usable location range.
2. **Interpretation** - a clear, context-rich explanation of what is happening or being conveyed in the book's own frame.
3. **Personal correlation, when supported** - a coherent, proportionate synthesis of the personal thought that emerged, interleaved with Rishi's verbatim lines where his phrasing carries voice, emotional truth, or decisive specificity. Omit this layer when the reader did not make a personal connection; never manufacture one to complete the shape.

The excerpt is not required to be brief. Treat it as the full passage-shaped unit behind the reflection: include the setup, exchange, development, and conclusion when those parts are needed for the passage to make sense on its own. Several paragraphs or adjacent pages are acceptable. Keep it bounded to the relevant scene or argument rather than copying a whole chapter indiscriminately.

The interpretation should optimize for immediate understanding on a future reread. Do the rigorous close reading internally, then render the result in plain language: state the essence early, explain the passage's key contrast or mechanism simply, name the concrete cost or implication, and finish with a memorable distillation. Context supports the interpretation; it must not become a scene recap. Use short paragraphs and ordinary language. Do not expose literary-analysis machinery in the visible note, compress a layered passage into an unsupported aphorism, or mistake expanded paraphrase for depth.

Here, **strong** means that the reading identifies the passage's underlying mechanism, tension, reversal, or implication and makes the details cohere. It does not mean dramatic, absolute, or overstated. **Accurate** means that every material claim is traceable to the passage or its verified context, that certainty is proportional to the evidence, and that the note does not silently turn a character's claim into the author's settled position.

The personal correlation is not a caption followed by selected quotations. Reconstruct the complete generative arc behind the connection: what the passage recognized, how it mapped onto lived experience, what distinctions or corrections emerged, what remained unresolved, and why it mattered. Let the editorial prose carry the reasoning; use quotations as evidence and preserved voice rather than as substitutes for synthesis. A rich discussion may require several paragraphs and multiple quotations.

Read [references/binding-format.md](references/binding-format.md) before drafting or revising bindings.

For full-book runs or changes to the presentation standard, also read [references/golden-example-the-quiet-cost-of-settling.md](references/golden-example-the-quiet-cost-of-settling.md). It is the user-approved regression anchor. Match its clarity, textual generosity, plain interpretation, and correlation depth without copying its length or wording mechanically. Do not revise the golden example unless the user explicitly asks to change the approved sample.

## Workflow

1. Locate the exact edition, normally under `/Users/rishiraghu/Documents/Books`. If multiple editions exist, identify the one used while reading. Never silently switch editions.
2. Gather the complete relevant source material: current ChatGPT reading threads, supplied highlights, written captures, the current task's follow-up reflections, and any existing raw transcript. When reading a thread, paginate to the end; do not rely on an earlier snapshot or only the turns already cited by an earlier draft.
3. Separate **generative material** from **orientation material**.
   - Generative: a passage produced interpretation, disagreement, emotional response, personal correlation, connection, or a thought that developed through discussion.
   - Orientation: plot recap, locating a scene, definition, corrected misunderstanding, or conversational filler.
   - Orientation alone does not produce a binding. If it develops into generative thought, use only the generative portion.
4. Group by the triggering passage, not by chat session or date. Several conversations may belong to one binding; one conversation may produce several bindings.
5. Locate the exact passage in the ebook. For PDFs, `scripts/book_text.py` can extract page text or search a phrase. Inspect surrounding text before selecting the excerpt.
6. Choose the complete excerpt that preserves the trigger's narrative or argumentative arc. Include enough preceding and following text to retain the setup, exchange, development, and conclusion. Do not use the voice transcript as the quotation authority. If the passage cannot be located confidently, mark the candidate unresolved and do not fabricate or reconstruct a quote.
7. Before drafting the interpretation, follow the close-reading and evidence protocol in [references/binding-format.md](references/binding-format.md). Read beyond the selected excerpt when necessary to verify the speaker, referents, narrative situation, consequences, and whether later text complicates the apparent meaning. Keep this analytical scaffolding out of the visible note.
8. Before drafting the personal correlation, follow the correlation-synthesis protocol in the format reference. Gather the whole generative span around the passage and identify its thought movement before selecting quotations.
9. Draft the three layers using the format reference. Render the interpretation with the plain-language presentation pattern in that reference. Attribute interpretations honestly. Assistant ideas may inform the interpretation only when supported by the book or clearly accepted in Rishi's subsequent reasoning; they never become personal correlation merely because the assistant said them.
10. Audit the interpretation separately for **strength** and **accuracy**, and audit the personal correlation separately for **coherence**, **completeness**, and **fidelity**, using the gates in the format reference. Revise if any gate fails; fluent prose cannot compensate for weak reasoning, loose textual support, or a quote collage.
11. Preserve provenance in a source record: book path and location, conversation title and thread ID, relevant turn IDs or timestamps, and other capture paths. Keep this metadata out of the visible prose unless the user requests it.
12. Review for reread value. Remove anything that recounts the conversation, repeats the excerpt, explains resolved confusion, or reads like a transcript summary. If most of the interpretation can be matched sentence-for-sentence to events already visible in the excerpt, replace the recap with a clear claim about the passage's underlying mechanism, tension, or implication and show how the text supports it.

## Source priority

1. Exact ebook edition for quotations and textual context.
2. Rishi's own messages and written captures for personal meaning.
3. Assistant messages as prompts or hypotheses, not evidence of Rishi's view.
4. External research only when requested, clearly separated from interpretation.

## Output and mutation boundary

- Draft in the current task's output area unless the user explicitly asks to write into the LifeOS Vault.
- Preserve raw transcripts separately; do not paste them into the book note.
- Do not update the canonical library index, mark a book finished, or replace an existing Vault note unless the user requests that mutation.
- A completed book may produce several strong bindings or none. Never target a quota.

## PDF helper

```bash
python3 scripts/book_text.py search "/path/to/book.pdf" "distinctive phrase"
python3 scripts/book_text.py extract "/path/to/book.pdf" --output /tmp/book-pages.txt
```

Use the bundled workspace Python when available because it includes `pdfplumber`.
