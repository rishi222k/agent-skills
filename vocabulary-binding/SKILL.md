---
name: vocabulary-binding
description: Create or update canonical LifeOS vocabulary word pages and connect their contextual occurrences across Obsidian notes. Use when Rishi asks what a word means, records vocabulary from a book or conversation, or wants vocabulary backlinks; do not rewrite raw source archives merely to add links.
---

# Vocabulary Binding

Turn a vocabulary capture into a reusable Obsidian concept note rather than leaving its meaning trapped inside one book or conversation.

Read [references/word-page-format.md](references/word-page-format.md) before creating a word page or changing the vocabulary library structure.

## Canonical model

- The canonical hub is `mind/vocabulary.md`.
- Canonical word pages live at `mind/vocabulary/<lemma-slug>.md`.
- One page owns the stable meaning of a word. Source notes own the particular sentence, interpretation, and location where it appeared.
- Each source note links the word to its canonical page. Each word page keeps an explicit occurrence list linking back to the source note and its relevant heading. Obsidian's automatic backlinks provide an additional reverse view.

## Workflow

1. Confirm that the reader deliberately captured or asked about the term. Do not automatically turn every unfamiliar-looking word in a source into vocabulary.
2. Search `mind/vocabulary/` by filename, title, aliases, and inflected forms before creating anything. Reuse the existing lemma page when it represents the same sense.
3. Choose the canonical lemma and part of speech. Preserve the source spelling as an alias or display label when it differs.
4. Establish the plain meaning and the meaning in the source sentence. If the exact sentence or intended sense cannot be verified, say so explicitly; a stable general definition may still be recorded, but never invent the missing context.
5. Create or update the canonical word page using the format reference.
6. Link the vocabulary entry in every synthesized LifeOS note that records this captured sense. Prefer the note's dedicated vocabulary section so the surrounding prose, exact excerpts, and established presentation remain unchanged. Use an aliased wikilink that preserves the visible wording and capitalization, for example `**[[mind/vocabulary/awed|awed]]**`.
7. Add one explicit occurrence entry on the word page for each distinct source note and context. Include the source heading, book or document locator, and a short explanation of the sense used there.
8. Add the word to `mind/vocabulary.md` if it is not already present. Keep the hub alphabetized and link-driven; do not duplicate the full word-page content.
9. Audit both directions: every source occurrence should reach the word page, and every explicit occurrence on the word page should resolve back to an existing source note.

## Boundaries

- Do not edit raw transcripts, imported articles, ebook files, or archival source captures merely to add wikilinks. Link the readable synthesis or working note instead.
- Do not create duplicate pages for capitalization, plural forms, or ordinary inflections. Use aliases and display text.
- Separate unrelated senses when merging them would make the page misleading. Use a disambiguated slug only when the senses genuinely require separate notes.
- Do not add personal associations, etymology, pronunciation, synonyms, or usage examples unless they were discussed or materially improve future understanding.
- Preserve approved notes and exact quotations. Do not decorate every repeated token with a link; one clear vocabulary link per source context is enough to create the Obsidian binding. If a link genuinely belongs inside a quotation, its display text must remain identical to the source wording.
- Never claim that a word occurred in a source when only a later vocabulary list named it. Record that provenance as unresolved.

## Completion audit

- canonical page reused or created without duplication;
- visible source wording preserved;
- plain and contextual meanings distinguished;
- every synthesized note containing a captured occurrence links to the canonical word page;
- explicit back-occurrences resolve;
- hub updated once;
- unresolved provenance remains honest; and
- raw sources remain untouched.
