# Changelog

## v2.2.0 — Dual-track image system, reels/video scripts, optional voice

Research-backed upgrade of Social Media Studio. Scope kept lean and dependency-free
(no new API keys required); analytics/scoring/Apify skills deliberately deferred to a
later version.

### Added
- **Track B image system — `image-prompt` skill.** Generates ready-to-paste Gemini
  (Nano Banana Pro / Nano Banana 2) image prompts using Google's current official formula
  — full-sentence "creative-director" briefs, exact on-image text in quotes, explicit
  aspect ratio — rather than the older keyword-list style. No Google API key needed; the
  user runs the prompt themselves and iterates before spending credits.
- **Carousel anatomy (formal spec)** in `visual-engine`: 5-8 slides, 4:5 (1080×1350),
  cover → body (≤15 words/idea, handle in footer) → CTA, with an identity badge that
  follows `brand.md` `IDENTITY_MODE` (company logo vs. personal head-shot).
- **Reels & video scripts** in `content-engine` (STEP 7): short-form (Reels/Shorts/TikTok,
  9:16, hook→retention→3 beats→CTA with on-screen overlays + B-roll notes) and YouTube
  long-form outline (SPF). Produced for ANY requested platform — never locked to one.
- **Optional `voice-builder` skill** (adapted from Charlie Hills' MIT-licensed
  social-media-skills): builds `about-me.md` + `voice.md` so `/social` drafts in a personal
  voice on top of `brand.md`. `brand.md` remains the always-on fallback.
- `brand.md`: `IDENTITY_MODE` (company|personal) + logo/head-shot fields; voice-layer note.
- `/social`: optional description prompt, natural-language single-platform selection,
  `--images` flag, voice-layer loading, Phase 4B image-strategy routing.

### Changed
- Platform image dimensions updated to 2026 (Instagram's Jan 2026 grid update makes 4:5
  the feed default for IG/LinkedIn/Facebook).
- `plugin.json` → 2.2.0; registers `image-prompt` and `voice-builder` skills.

### Sources
- Google DeepMind — How to create effective image prompts with Gemini Image:
  https://deepmind.google/models/gemini-image/prompt-guide/
- Google Cloud — The ultimate Nano Banana prompting guide (Mar 2026):
  https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana
- Google — 7 tips to get the most out of Nano Banana Pro (Nov 2025):
  https://blog.google/products-and-platforms/products/gemini/prompting-tips-nano-banana-pro/
- 2026 platform image sizes — Hootsuite & Buffer social-media-image-size guides.
- Strategy/architecture — internal v2.2 enhancement roadmap (Kimi research doc).
- Skill patterns (voice-builder, gemini-carousel/infographic) — Charlie Hills'
  social-media-skills, MIT License: https://github.com/charlie947/social-media-skills

## v1.0.0
- Initial release: `/social` → content-engine + visual-engine, 6 platforms, 7 themes, A/B, PNG export.
