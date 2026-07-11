---
name: yt-transcribe
description: Turn YouTube videos/Shorts into transcript reports with intelligently selected frame snapshots and timestamp links, using the yt2md CLI. Works on a single URL, a list of URLs, or any note/folder containing YouTube links. Use when the user says "transcribe this video", "get a transcript of this Short", drops a YouTube URL to capture into notes, or invokes /yt-transcribe.
---

# YouTube Transcriber

Produces one markdown **transcript report per video**: readable paragraphs, a
clickable timestamp link on every paragraph, and JPEG snapshots embedded at
the moments that genuinely need to be *seen* (exercise form, technique demos,
diagrams, before/afters).

Built on [yt2md](https://github.com/rishi222k/yt2md), which handles the
deterministic work: it fetches YouTube captions when they exist (manual
preferred, then auto-generated) and falls back to local Whisper transcription
(free, CPU) when they don't — the typical case for Shorts. This skill supplies
the judgment yt2md deliberately leaves out: *which* moments deserve a picture.

## Prerequisites

```sh
pip install git+https://github.com/rishi222k/yt2md
```

Everything else (yt-dlp, faster-whisper, bundled ffmpeg) comes with it.
If `yt2md` isn't on PATH after install, `python -m yt2md` works identically.

## Inputs and outputs

- **Target** — any of: a YouTube URL, several URLs, a file, or a folder. For
  files/folders, scan for YouTube URLs (`youtube.com/watch`,
  `youtube.com/shorts/`, `youtu.be/`); strip tracking params like `?si=`.
- **Output directory** — where the user says; if unstated and not obvious
  from context, ask once. Reports land as `<outdir>/Transcript - <video
  title>.md`, frames as `<outdir>/media/<video-id>/frame-MM-SS.jpg`.

**Hard rules:**
- **One video = one report.** Never combine multiple videos into one file,
  even when they came from the same source note.
- **The report is named after the video's own title** (sanitize characters
  the OS forbids in filenames; trim absurdly long titles sensibly).
- **Never modify the source note** the URL came from.
- **Idempotency:** skip a URL whose video id already appears in an existing
  transcript report at the destination; report the skip rather than redoing it.

## Workflow

### 1. Transcribe

```sh
yt2md get <url> -o <scratch dir> --json
```

Prefer a scratch/temp dir for the raw tool output — the polished report you
write in step 3 is the deliverable, not the raw file. If yt-dlp hits a
bot-check ("confirm you're not a bot"), retry with
`--cookies-from-browser <their browser>`. Read the produced `transcript.md`
fully; `segments.json` has fine-grained per-line timings.

### 2. Select frames — the judgment step

Read the transcript and decide which moments genuinely benefit from a
snapshot. **Zero is a valid answer** — a talking-head clip with no visual
payload gets no frames. Cap around 15 for even a long, demo-dense video.
Worth a frame: physical form/technique being demonstrated, anything drawn or
shown on screen, a visual comparison. Not worth a frame: someone talking.

Pick each frame's timestamp from the segment timing of the sentence it
illustrates; nudge a second or two later when the wording implies the demo
follows the sentence ("like this…"). Then:

```sh
yt2md frames <url> -t <ts,ts,…> -o <outdir>/media/<video-id>
```

Spot-check at least one extracted frame by viewing it — confirm it shows what
the text claims before embedding.

### 3. Assemble the report

Write `<outdir>/Transcript - <video title>.md`:

```markdown
---
title: "Transcript - <video title>"
video_title: <exact title>
channel: <channel>
url: <clean url>
video_id: <id>
upload_date: <date>
duration: <duration>
transcript_source: <captions:manual | captions:auto | whisper:model>
source_note: <path/link to the note the URL came from, if any>
generated: <today>
tool: yt2md
---

# Transcript - <video title>

> [Watch on YouTube](<url>) · <channel> · <duration>

## Transcript

**[00:00](https://youtu.be/<id>?t=0)** …paragraph…

![](media/<video-id>/frame-00-12.jpg)

**[00:12](https://youtu.be/<id>?t=12)** …the paragraph that frame illustrates…
```

- Keep yt2md's timestamped paragraph links; split an over-long paragraph at
  natural sentence boundaries using `segments.json` timings so each selected
  frame sits directly beneath the text it illustrates.
- Light cleanup of auto-caption text is fine (punctuation, casing); never
  paraphrase or summarize — this is a transcript, the user wants the real words.
- Image links: standard relative markdown by default. If the destination is
  an Obsidian vault, use wikilink embeds (`![[media/<id>/frame-00-12.jpg]]`)
  so links survive note moves, and adjust the media folder to the vault's
  attachment convention if it has one.

### 4. Report back

Per video: title, transcript source (captions vs whisper), frame count with a
one-line rationale (including "0 — talking head" when so), and the output
path. List skipped/failed URLs with reasons.

## Notes

- Transcripts and frames are derived from other people's videos — they're for
  the user's private notes, not for republishing.
- Whisper on music-heavy or meme-edited clips can be imperfect; if a
  transcript reads as garbage, say so instead of building a report on it.
