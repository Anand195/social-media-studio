# Social Media Studio — User Manual (v2.2)

How to install, run, and read the output of Social Media Studio inside Claude Code.

---

## 1. Install

```bash
/plugin marketplace add Anand195/social-media-studio
/plugin install social-media-studio
/reload-plugins
```

Then open `brand.md` and fill in your brand (name, handles, colours, CTAs, IDENTITY_MODE).
That file is loaded automatically at every session start — edits apply instantly, no reload.

---

## 2. Run it

```bash
/social [your topic]
```

You can give **just a topic** — the studio will optionally ask if you want to add an
angle or detail (you can skip it). Examples:

| Goal | Command |
|------|---------|
| All 6 platforms | `/social AI automation for real estate` |
| One platform only | `/social our case study --platforms lk` |
| A few platforms | `/social n8n tips --platforms ig,lk,yt` |
| Force a theme | `/social Claude vs Gemini --theme claude-theme` |
| Custom handle | `/social launch day as BrandName --platforms ig,lk` |
| **Also get AI image prompts** | `/social cold email tips --images` |

**You are never locked to one platform.** Ask in plain language too — "make a LinkedIn
version", "give me the Reel and the YouTube Short", "just Instagram and Facebook".

### Optional extras
- `build my voice` → runs **voice-builder**: a short interview + 3-5 writing samples →
  `about-me.md` + `voice.md`. After that, `/social` writes in *your* voice (brand.md stays the fallback).
- `design an image for this` / `--images` → runs **image-prompt** (Track B): a ready-to-paste
  Gemini (Nano Banana) prompt you run yourself.

---

## 3. What you get — the HTML output

`/social` produces **one self-contained HTML file** and shows it to you. Open it in any
browser. Layout:

```
┌───────────────────────────────────────────────┐
│  HEADER: brand · topic · theme · Download All   │
├───────────────────────────────────────────────┤
│  TABS:  Instagram  LinkedIn  X  YouTube  TikTok  Facebook │
├───────────────────────────────────────────────┤
│  For the active tab:                            │
│   • A/B toggle (Variant A / Variant B)          │
│   • Copy blocks (each has a “Copy” button)      │
│   • Visual mockup / carousel preview            │
│   • Download button for that platform           │
├───────────────────────────────────────────────┤
│  Research sources (clickable)                   │
└───────────────────────────────────────────────┘
```

### How to copy
- Every text block has a **Copy** button — click it, the text is on your clipboard.
- Switch **Variant A / B** to copy the alternative angle.
- The **carousel** has ‹ › arrows to step through slides.
- **Download All** (top-right) saves the whole page; each tab has its own download too.

### Where each thing lives (per platform)

| Platform | What the HTML gives you |
|----------|-------------------------|
| **Instagram** | Caption (A + B), 30 hashtags, **carousel** (cover → body → CTA), **Reel script** (9:16, hook + beats + overlays + B-roll), **AI image prompt** (Track B, 4:5) |
| **LinkedIn** | Post (A contrarian + B authority), hashtags, carousel (4:5, 1080×1350) |
| **Twitter / X** | 7-tweet thread, each tweet copy-ready, hashtags in the last tweet |
| **YouTube** | **Title** (≤70 chars), **Description** with chapters/timestamps, **SEO keywords**, **Tags**, thumbnail text, **thumbnail image prompt** (Track B, 16:9), **Short script** (9:16) and **long-form outline** |
| **TikTok** | 60s script (timestamped), on-screen overlays, caption + hashtags |
| **Facebook** | Post copy, image concept, hashtags |

> Tip: ask for a video script on **any** platform — Instagram Reel, YouTube Short,
> YouTube long-form, TikTok, Facebook Reel, LinkedIn video. They all reuse the same
> verified research, only the format changes.

---

## 4. Images — two tracks

**Track A — rendered graphics (default, no tools needed).**
Carousels, quote/stat cards and platform mockups are rendered in the HTML and export to
real PNGs:

```bash
pip install playwright && playwright install chromium
python scripts/export.py --all --slides 6 --file social-studio.html
# or one platform: python scripts/export.py --platform ig
```

**Track B — AI image prompts (`--images`).**
For photographic / illustrative / whiteboard / hero / thumbnail art, the studio gives you
a **ready-to-paste Gemini (Nano Banana) prompt**. Steps:

1. Copy the prompt block from the HTML (or chat).
2. Open Gemini or Google AI Studio with image generation on (Nano Banana / Nano Banana Pro).
3. (Text-heavy image?) Confirm the on-image wording first, then paste the prompt.
4. Generate, then upscale with the in-product resolution dropdown (2K/4K).

Prompts already include the correct 2026 aspect ratio and your brand colours/identity.

---

## 5. Carousel anatomy

Carousels are 4:5 (1080×1350), 5–8 slides:

- **Slide 1 — Cover:** the hook headline, full-bleed brand background, small handle.
- **Slides 2…N-1 — Body:** one idea each, ≤15 words on-card, handle in the footer.
- **Slide N — CTA:** your CTA + handle + identity badge — your **company logo** or your
  **personal head-shot**, set by `IDENTITY_MODE` in `brand.md`.

---

## 6. Brand & identity (`brand.md`)

| Field | Purpose |
|-------|---------|
| `BRAND_NAME`, `HANDLE_*` | Name + per-platform handles |
| `PRIMARY/ACCENT/DARK` | Brand colours used by themes and image prompts |
| `CTA_PRIMARY/...` | CTA options; the studio picks the best fit |
| `IDENTITY_MODE` | `company` (logo) or `personal` (head-shot) on carousel CTA + image prompts |
| `LOGO_IMAGE` / `PROFILE_IMAGE` | Optional logo / head-shot path |
| `DEFAULT_THEME` | Which of the 7 themes loads by default |

If `about-me.md` + `voice.md` exist (from voice-builder), they layer a personal voice on top.

---

## 7. Sample output

See [`examples/sample-google-io-antigravity-2026.html`](examples/sample-google-io-antigravity-2026.html)
for a full, real example covering all 6 channels (topic: Google I/O 2026 / Antigravity 2.0),
including SEO fields and Track B image prompts. Open it in a browser to click through the
tabs, A/B toggle and carousel.

---

## 8. Notes
- Content is research-backed — the studio web-searches before writing and lists sources.
- It never auto-posts; you copy and publish.
- Verify facts before posting, especially fast-moving news topics.
