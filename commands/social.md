---
name: social
description: >
  Generate multi-platform social media content. Usage: /social [topic]
  Optional flags: --theme [scaleyukti|webwave|whiteboard|claude-theme|gemini-theme|universal-ai|alliance]
  --platforms [ig,lk,tw,yt,tt,fb] --ab (show A/B variants, default ON)
  Example: /social "AI automation for real estate developers"
  Example: /social "Claude vs Gemini" --theme claude-theme
---

# /social Command — Orchestration Chain

When this command fires, execute the following pipeline in strict sequence.
Do NOT skip any step. Do NOT combine steps.

## PIPELINE

### PHASE 1 — BRAND LOAD
Read brand context from session memory (loaded by SessionStart hook).
Extract: BRAND_NAME, handles, CTA options, colors, DEFAULT_THEME, voice rules.
If session memory is empty, read brand.md directly.

### PHASE 2 — INPUT PARSE
From the user's /social command, extract:
- topic (required — everything after /social)
- platforms (from --platforms flag, or default: all 6)
- theme (from --theme flag, or from brand.md DEFAULT_THEME, or auto-detect from topic)
- ab_mode (from --ab flag, default: true)
- handle override (if user says "use @handle" or "as BrandName" in topic)

Theme auto-detection rules (check topic for these keywords BEFORE using default):
- "claude" OR "anthropic" in topic → suggest claude-theme
- "gemini" OR "google ai" in topic → suggest gemini-theme
- "all AI" OR 3+ AI model names in topic → suggest universal-ai
- "explain" OR "how does" OR "whiteboard" in topic → suggest whiteboard
- Default: use brand.md DEFAULT_THEME

If theme auto-detected differs from default → notify user:
"Topic mentions [X] — using [theme] theme. Add --theme [default] to override."

### PHASE 3 — INVOKE content-engine SKILL
Hand off to the content-engine skill with:
- topic
- platforms list
- brand voice rules
- ab_mode flag
- handle (from brand.md or override)

Wait for content-engine to return structured content object.
Do NOT generate HTML yet.

### PHASE 4 — INVOKE visual-engine SKILL
Hand off to the visual-engine skill with:
- structured content object from Phase 3
- theme identifier
- brand colors from brand.md
- platforms list

Visual-engine generates the complete HTML file.

### PHASE 5 — DELIVER
1. Show a brief summary of what was generated (platforms, theme, A/B status)
2. Save HTML to output path
3. Present the file using present_files tool
4. List research sources used (cite 3-5 key stats/sources)
5. Print quick-copy commands for Playwright PNG export

### FAILURE HANDLING
If web search returns no results for a platform → use brand-relevant placeholder content, flag it:
"Limited live data for [platform] — content based on frameworks, verify before posting."
