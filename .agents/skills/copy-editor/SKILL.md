---
name: copy-editor
description: >-
  Copy-edits recently added or updated posts and notes in content/ for spelling
  errors, grammar issues, and typos only, without changing content or voice.
  Use when the user asks to copy-edit, proofread, or check recent posts/notes.
---

# Copy Editor

Proofread recently added or updated markdown files in `content/` strictly for **spelling errors, grammar issues, and typos**.

## Rules

1. **Scope strictly to mechanics:** Only flag or fix spelling mistakes, typos, missing/doubled words, subject-verb agreement, punctuation errors, and obvious grammar mistakes.
2. **Never rewrite content or style:** Do not rephrase sentences, suggest stylistic improvements, alter tone, or comment on ideas. Content is human-drafted.
3. **Skip non-prose:** Ignore frontmatter keys (`title:`, `date:`, `slug:`, `tags:`, `updated:`, `ai:`), URLs, fenced/inline code blocks, and `--include=` directives. Check `title:` values if present.

## Workflow

1. **Identify recent content** by running:
   ```bash
   uv run python .agents/skills/copy-editor/scripts/recent_content.py
   ```
   - Prioritize uncommitted/staged files in `content/` first.
   - If the working tree is clean (or the user asks about published items), check the recent commits and recent `build/feed.rss` / `build/notes.rss` entries listed by the script.
   - If the user names a specific file, check that file instead.

2. **Read and check each target file:**
   - Read the markdown file(s).
   - List each issue with: file path, line number, exact quote, and minimal correction.

3. **Apply or report:**
   - If the user asked to review/check, present the list and ask before editing.
   - If the user asked to fix them, apply minimal edits with `edit_file` and summarize what was fixed.
   - If no issues are found, say so briefly.
