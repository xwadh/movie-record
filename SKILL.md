---
name: movie-record
description: Use when the user wants to record a watched movie into an Obsidian film knowledge base, especially Chinese prompts like "我最近看了电影xxx", "记录一下电影xxx", or requests to summarize a film and polish personal reflections.
---

# Movie Record

## Overview

Record watched films as sourced Chinese Markdown notes in the user's Obsidian movie vault: `/Users/willian/Documents/Obsidian Vault/电影`.

The skill balances two things: factual film context from cited public sources, and the user's own reflection without inventing private feelings.

## Workflow

1. Extract the movie title, year if provided, and any raw personal notes from the user's message.
2. If the movie identity is ambiguous, ask a concise clarification before researching.
3. Search current public sources for factual details. Prefer Douban, IMDb, Wikipedia, official pages, or encyclopedia-style sources.
4. Capture source URLs for all factual metadata and synopsis claims.
5. Draft the note in Chinese using `references/note-template.md`.
6. Polish the user's reflection only from what they provided. If they gave no feeling, ask for it or write `待补充`.
7. Save the final note with `scripts/write_movie_note.py`.

## Research Rules

- Cite sources in `## 资料来源`.
- Do not copy long plot summaries, reviews, or copyrighted text.
- Separate facts from interpretation.
- If sources disagree on year, director, country, or title, mention the discrepancy briefly and prefer the most authoritative source.
- If web access is unavailable, tell the user and create a draft note with `资料待补充` markers instead of pretending research happened.

## Reflection Rules

- Preserve the user's meaning, emotional stance, and uncertainty.
- Improve clarity, rhythm, and specificity.
- Do not invent scenes the user remembered, emotions the user did not express, or life experiences the user did not mention.
- When the user's note is very short, expand gently as an interpretation, not as a claimed memory.

## Obsidian Note Rules

- Use the vault directory `/Users/willian/Documents/Obsidian Vault/电影`.
- Filename format: `电影名 (年份).md` when year is known; otherwise `电影名.md`.
- Include YAML frontmatter and the required sections from `references/note-template.md`.
- Use tags such as `电影`, `电影记录`, genre tags, and optional director or country tags.
- Never overwrite an existing note unless the user explicitly asks to update it.

## Writing the File

After drafting the complete Markdown note, run:

```bash
python3 scripts/write_movie_note.py --title "电影名" --year "年份" --content-file /path/to/draft.md
```

Use `--overwrite` only after the user explicitly approves replacing an existing note.

## Baseline Failures This Skill Prevents

| Failure | Required behavior |
| --- | --- |
| Summary has no sources | Add source links or mark facts as needing research |
| Personal reflection is fabricated | Ask, preserve, or use `待补充` |
| Notes have inconsistent structure | Follow `references/note-template.md` |
| Existing note is overwritten | Refuse unless `--overwrite` is explicitly approved |
