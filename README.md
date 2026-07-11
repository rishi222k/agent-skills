# agent-skills

Reusable, general-purpose skills for AI coding agents (built for
[Claude Code](https://claude.com/claude-code), portable to any harness that
reads `SKILL.md` files).

Each skill is a folder with a `SKILL.md`: frontmatter that tells the agent
*when* to activate it, and a body that tells it *how* to do the job well —
including the judgment calls a plain script can't make.

## Skills

| Skill | What it does |
|---|---|
| [yt-transcribe](yt-transcribe/) | Turns YouTube videos/Shorts into markdown transcript reports — timestamped paragraph links plus intelligently selected frame snapshots — using the [yt2md](https://github.com/rishi222k/yt2md) CLI. Caption-first, free local Whisper fallback for caption-less videos. |

## Install

Copy a skill folder into your skills directory:

```sh
# Claude Code, user-level (all projects)
cp -r yt-transcribe ~/.claude/skills/

# or project-level
cp -r yt-transcribe your-project/.claude/skills/
```

Then invoke it (`/yt-transcribe <url>`) or just ask in natural language
("transcribe this Short into my notes").

Skills may list their own prerequisites — `yt-transcribe` needs
`pip install git+https://github.com/rishi222k/yt2md`.

## Design philosophy

Deterministic work belongs in tools; judgment belongs in skills. `yt2md`
doesn't decide which video moments deserve a snapshot — the skill has the
agent read the transcript and choose (zero frames for a talking head, one per
technique cue for a form demo). Pairing a dumb tool with a judgment-bearing
skill keeps both halves simple, testable, and reusable.

Skill outputs derived from other people's content (transcripts, frames) are
for your private notes — publish the skills, not the outputs.

## License

MIT
