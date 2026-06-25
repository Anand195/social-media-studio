---
name: social
description: >
  Generate multi-platform social media content. Usage: /social [topic]
  Optional flags: --theme [scaleyukti|webwave|whiteboard|claude-theme|gemini-theme|universal-ai|alliance]
  --platforms [ig,lk,tw,yt,tt,fb] --ab (show A/B variants, default ON) --images (also output AI image prompts)
  Example: /social "AI automation for real estate developers"
  Example: /social "Claude vs Gemini" --theme claude-theme --platforms lk,tw
---

# /social Command — Orchestration Chain

When this command fires, execute the following pipeline in strict sequence.
Do NOT skip any step. Do NOT combine steps.

## PIPELINE

### PHASE 1 — BRAND LOAD
Read brand context from session memory (loaded by SessionStart hook).
Extract: BRAND_NAME, handles, CTA options, colors, DEFAULT_THEME, voice rules,
IDENTITY_MODE (company|personal) and the matching logo/profile fields.
If session memory is empty, read brand.md directly.

VOICE LAYER (optional): if `about-me.md` and `voice.md` exist in the project root
(built by the voice-builder skill), read them and pass them to content-engine so the
copy is drafted in that personal voice ON TOP of brand.md. If absent, brand.md tone
is the fallback — never block on missing voice files.

### PHASE 2 — INPUT PARSE
From the user's /social input, extract:
- topic (required — everything after /social, OR the topic from the surrounding chat)
- description / extra context (OPTIONAL — only if the user provided it)
- platforms (see PLATFORM SELECTION below)
- theme (from --theme flag, or brand.md DEFAULT_THEME, or auto-detect from topic)
- ab_mode (from --ab flag, default: true)
- want_images (true if --images flag OR the user asked for images/graphics/carousel art)
- handle override (if user says "use @handle" or "as BrandName")

OPTIONAL DESCRIPTION:
- If the user gave ONLY a bare topic with no context, you MAY ask ONE short line:
  "Want to add any angle, audience, or detail? (optional — press enter to skip)".
  Do not force it. If they skip, proceed with the topic alone. Never block.

PLATFORM SELECTION (never lock the user to one platform):
- Default (no platform stated): all 6 — Instagram, LinkedIn, Twitter/X, YouTube, TikTok, Facebook.
- Honor the --platforms flag (ig,lk,tw,yt,tt,fb).
- Honor natural language in the topic/chat, e.g. "make a LinkedIn version" → lk only;
  "just Instagram and YouTube" → ig,yt; "give me the TikTok and Reels script" → tt + ig reel.
- The user can ask for ANY platform's video/Reel/Short script on demand (see content-engine
  STEP 8). Always produce exactly the platforms requested — no more, no fewer.

Theme auto-detection (check topic for these BEFORE using default):
- "claude" OR "anthropic" → claude-theme
- "gemini" OR "google ai" → gemini-theme
- "all AI" OR 3+ AI model names → universal-ai
- "explain" OR "how does" OR "whiteboard" → whiteboard
- Default: brand.md DEFAULT_THEME

If theme auto-detected differs from default → notify:
"Topic mentions [X] — using [theme] theme. Add --theme [default] to override."

### PHASE 3 — INVOKE content-engine SKILL
Hand off to content-engine with: topic, optional description, platforms list,
brand voice rules (+ voice.md/about-me.md if present), ab_mode, handle.
Wait for the structured content object. Do NOT generate HTML yet.

### PHASE 4 — INVOKE visual-engine SKILL  (Track A — rendered graphics)
Hand off to visual-engine with: the structured content object, theme identifier,
brand colors, IDENTITY_MODE, platforms list.
visual-engine renders the self-contained HTML (carousels, cards, mockups) that export
to real PNGs via export.py. This is the default visual deliverable — no external tool needed.

### PHASE 4B — IMAGE STRATEGY  (Track B — AI image prompts, when asked)
Two visual tracks exist; pick per content type, and follow want_images:
- Track A (visual-engine, above): structured graphics — carousels, quote cards, stat
  cards, comparison tables, platform mockups. Brand-exact, instant PNG, zero dependency.
- Track B (image-prompt skill): photographic / illustrative / whiteboard / hero / thumbnail
  imagery. Output a ready-to-paste Gemini (Nano Banana) prompt the user runs themselves.

If want_images is true, OR the content needs AI art (e.g. Facebook "image_concept",
Instagram hero, YouTube thumbnail photo), invoke the image-prompt skill and pass the
relevant platform + content. If want_images is false, do NOT generate Track B prompts —
just mention "add --images for ready-to-paste AI image prompts."

### PHASE 5 — DELIVER
1. Brief summary of what was generated (platforms, theme, A/B status, image tracks used)
2. Save HTML to output path
3. Present the file using present_files tool
4. List research sources used (cite 3-5 key stats/sources)
5. If Track B prompts were produced, present them in copy-ready code blocks
6. Print quick-copy commands for Playwright PNG export

### FAILURE HANDLING
If web search returns no results for a platform → use brand-relevant placeholder content,
flag it: "Limited live data for [platform] — content based on frameworks, verify before posting."
