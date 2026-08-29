# Book note format

## Default section order

Use this order when the source material supports it. Omit unsupported sections rather than leaving placeholders.

1. **Book title** — rely on Obsidian's inline filename title in the canonical Vault note; use `# Book title` only in an export or environment without an inline title.
2. **Book record** — author, edition, reading status or dates when known, and a one-line note purpose.
3. **Reading bindings** — substantial passage-bound thinking from the reading.
4. **Highlights** — deliberately marked passages not fully developed into bindings, grouped by meaning.
5. **Vocabulary** — contextual dictionary entries from the reading.
6. **Reading experience** — whole-book reaction, expectations, resistance, or what did and did not land.
7. **Closing synthesis** — the few ideas that remain after finishing; not a plot summary.
8. **Recall prompts** — a small set of questions worth returning to.
9. **Connections** — only verified cross-book or LifeOS relationships.
10. **Sources** — edition, conversations, captures, screenshots, and provenance note.

The durable core is the source-backed material. Do not force every book to use the same number of sections or entries.

## Book record

For the canonical Obsidian note, use a reader-facing filename and do not repeat it as an H1. A two-column metadata table can make its first real row the Markdown header instead of introducing a blank header band:

```markdown
| **Author** | Paulo Coelho |
|---|---|
| **Status** | Completed — 28 August 2026 |
| **Edition used for excerpts** | Ebook PDF in the LifeOS Books folder |
```

## Collapsible reading binding

Use a native Obsidian callout collapsed by default. Prefix every interior line with `>`.

```markdown
> [!note]- The quiet cost of settling
>
> #### Excerpt
>
> > Exact passage from the book.
>
> *Location: PDF pp. 93–94*
>
> #### Interpretation
>
> Plain interpretation following the reading-bindings skill.
>
> #### Personal correlation
>
> Coherent source-backed correlation, included only when supported.
```

The callout title is the conceptual binding title. Do not add a separate heading for the same binding. Preserve the full approved prose inside the accordion.

## Highlight section

Group highlights by concept, not screenshot order or page order. A thematic group may contain one or several selections.

```markdown
### Presence without passivity

> [!quote]- Highlight
>
> > Exact highlighted passage.
>
> *Location: PDF p. 69*
>
> **Quick interpretation:** A short, plain explanation of what the passage is saying and why this detail matters.
```

When a highlight is already developed inside a binding, avoid copying the full passage again. A short cross-reference is enough.

## Vocabulary section

Prefer a compact table when entries fit cleanly. Link every term to its canonical LifeOS vocabulary page:

```markdown
| Word | Meaning here | Context | Location |
|---|---|---|---|
| **[[mind/vocabulary/sacristy\|sacristy]]** | A room in a church where sacred objects and vestments are kept. | “...where the sacristy had once stood.” | PDF p. 14 |
```

Escape the alias separator as `\|` whenever a wikilink appears inside a Markdown table. An unescaped `|` is parsed as a new table column and breaks both the row and the link.

Use a short definition block instead when nuance, pronunciation, or multiple senses require more room. Keep the book's use primary; generic dictionary detail is secondary.

The shared page owns the durable definition and its cross-source occurrence history. The book note owns what the word meant in this book. Follow the vocabulary-binding skill to create or update both sides and the `mind/vocabulary.md` hub.

For a recovered word whose sentence is not verifiable:

```markdown
### Unresolved vocabulary provenance

- [[mind/vocabulary/enigmatic|enigmatic]] — named in the Alchemist vocabulary conversation, but its original sentence was not found in the edition currently in scope.
```

## Reading experience

This section may preserve:

- what the reader expected the book to become;
- what felt powerful, strange, unconvincing, or unresolved;
- how the reading method itself affected the experience; and
- whole-book judgments that do not belong to a single excerpt.

Write a coherent retrospective, not a diary chronology or transcript summary.

## Closing synthesis

State what the book ultimately made available in this reading. Preserve tensions such as inspiration versus skepticism. Do not turn every binding into one summary paragraph or claim the book established a life principle that the reader has not adopted.

## Recall prompts

Use a small number of questions that retrieve the book's central distinctions and personal stakes. Avoid questions answerable by copying a heading.

## Sources and provenance

The visible source section can remain compact. Keep detailed turn IDs and highlight-routing records in a sidecar when they would clutter the note.

Recommended source metadata:

- exact ebook path and edition;
- conversation titles and IDs;
- written-capture paths;
- highlight screenshot or export paths;
- vocabulary conversation IDs;
- date sources were last refreshed; and
- unresolved attribution or quotation issues.
