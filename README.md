# movie-record

`movie-record` is a Codex skill for turning watched movies into sourced Obsidian notes. It is designed for prompts such as:

```text
我最近看了电影一代宗师，感觉章子怡演得很好
记录一下电影花样年华
帮我把某部电影写进电影知识库
```

## What It Does

The skill helps Codex:

- identify the movie and clarify ambiguous titles;
- search public sources such as Douban, IMDb, Wikipedia, official pages, or encyclopedia-style references;
- summarize factual movie information with source links;
- polish the user's own viewing notes without inventing personal feelings;
- write a consistent Markdown note into an Obsidian movie vault.

## Repository Structure

```text
.
├── SKILL.md
├── agents/
│   └── openai.yaml
├── references/
│   └── note-template.md
└── scripts/
    └── write_movie_note.py
```

- `SKILL.md`: main workflow and guardrails for the skill.
- `references/note-template.md`: canonical Obsidian movie note template.
- `scripts/write_movie_note.py`: safe writer for creating Markdown notes.
- `agents/openai.yaml`: Codex UI metadata.

## Obsidian Output

By default, notes are written to:

```text
/Users/willian/Documents/Obsidian Vault/电影
```

The filename format is:

```text
电影名 (年份).md
```

If the year is unknown, the filename falls back to:

```text
电影名.md
```

The writer refuses to overwrite an existing note unless `--overwrite` is explicitly passed after user approval.

## Manual Writer Usage

After drafting a Markdown note:

```bash
python3 scripts/write_movie_note.py \
  --title "一代宗师" \
  --year "2013" \
  --content-file /path/to/draft.md
```

Use overwrite only when you intentionally want to replace an existing note:

```bash
python3 scripts/write_movie_note.py \
  --title "一代宗师" \
  --year "2013" \
  --content-file /path/to/draft.md \
  --overwrite
```

## Skill Rules

- Always cite sources for factual movie information.
- Do not paste long copyrighted plot summaries or reviews.
- Preserve the user's reflection and emotional stance.
- Do not fabricate personal viewing experiences.
- Ask for missing personal details, or write `待补充`.
- Keep note structure consistent with `references/note-template.md`.

## Installing Locally

Clone or copy this repository into your Codex skills directory:

```bash
mkdir -p ~/.codex/skills
git clone git@github.com:xwadh/movie-record.git ~/.codex/skills/movie-record
```

Restarting or opening a new Codex thread may be needed for the skill list to refresh.
