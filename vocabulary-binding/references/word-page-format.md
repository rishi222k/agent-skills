# Vocabulary word-page format

## Hub

Use `mind/vocabulary.md` as a small navigation surface. Group alphabetically only when the library becomes large enough to benefit. Each entry contains the wikilink, part of speech, and a one-line meaning.

```markdown
| Word | Part of speech | Plain meaning |
|---|---|---|
| [[mind/vocabulary/sacristy\|sacristy]] | noun | A room in a church where sacred objects and vestments are kept. |
```

Inside Markdown tables, escape the wikilink alias separator as `\|`. Without the backslash, Markdown treats the alias separator as a column boundary.

## Canonical page

```markdown
---
type: vocabulary
word: sacristy
part_of_speech: noun
aliases:
  - Sacristy
tags:
  - mind/vocabulary
---

# Sacristy

## Meaning

A room in a church where sacred objects, vestments, and other items used in worship are kept.

## In context

### [[mind/library/books/The Alchemist|The Alchemist]]

> “...where the sacristy had once stood.”

Here it identifies the former church room whose ruins now contain the sycamore.
*Location: PDF p. 14*

## Occurrences

- [[mind/library/books/The Alchemist#Vocabulary|The Alchemist — Vocabulary]] — encountered in the description of the ruined church, PDF p. 14.
```

Use lowercase filenames for ordinary words. The visible page heading follows normal display capitalization.

## Multiple occurrences

Create one occurrence entry per distinct note and contextual use, not one entry per repeated token. If a word appears several times in the same passage or book with the same sense, combine the page locations in one entry. Add separate entries when the sense or source context differs materially.

## Unresolved source context

A named vocabulary word may receive a canonical page even when its original book sentence cannot be found. Keep its general meaning separate from the provenance gap:

```markdown
## In context

### [[mind/library/books/The Alchemist|The Alchemist]]

Named in the Alchemist vocabulary conversation, but the original sentence was not found in the ebook edition currently in scope. The intended sense therefore remains unverified.

## Occurrences

- [[mind/library/books/The Alchemist#Unresolved vocabulary provenance|The Alchemist — unresolved vocabulary]] — vocabulary conversation only; exact book location unavailable.
```

Do not supply a quotation or book-specific interpretation in this case.

## Linking inside source notes

- Link every dedicated vocabulary entry so each source note binds to the word page. Add prose-level links only when they improve navigation; do not turn repeated words or exact excerpts into visual link clutter.
- Use display aliases to preserve grammar, capitalization, and existing emphasis: `**[[mind/vocabulary/awed|awed]]**`, `**[[mind/vocabulary/moorish|Moorish]]**`.
- Do not link inside raw source archives solely for graph completeness.
- Avoid linking a term to itself inside its canonical word page.
