# Social Media Studio — Claude Code Plugin

Generate researched, branded, A/B-tested social media content for **6 platforms** in a single command. Works inside Claude Code.

One `/social [topic]` → research-backed copy **plus reels/video scripts** for Instagram, LinkedIn, Twitter/X, YouTube, TikTok, and Facebook, rendered as a downloadable HTML page with **7 visual themes** and A/B variants. **v2.2** adds a dual-track image system (brand-exact HTML/PNG graphics + ready-to-paste Gemini Nano Banana prompts) and an optional `voice-builder` for personalised tone.

---

## Quick Install

```bash
# Step 1 — Add this marketplace
/plugin marketplace add Anand195/social-media-studio

# Step 2 — Install the plugin
/plugin install social-media-studio

# Step 3 — Reload plugins
/reload-plugins
```

> **Requirements:** Claude Code with plugin support enabled.

---

## Usage

### Basic
```bash
/social AI automation for real estate developers
```

### With theme override
```bash
/social Claude vs GPT-4 comparison --theme claude-theme
```

### Specific platforms only
```bash
/social n8n workflow tips --platforms ig,lk,tw
```

### Custom brand handle
```bash
/social our new product launch as BrandName --platforms lk,ig
```

### With AI image prompts (Track B)
```bash
/social cold email tips --platforms lk,ig --images
```

### One platform on demand (never locked to one)
```bash
/social our case study --platforms lk        # "make a LinkedIn version"
```

### Personalise the voice (optional)
```text
build my voice          # runs voice-builder → about-me.md + voice.md
design an image for this # runs image-prompt → ready-to-paste Gemini prompt
```

---

## Themes

| Flag | Theme | Best for |
|------|-------|----------|
| (default) | Your Brand | All general content |
| `--theme webwave` | Webwave Purple | Creative/design topics |
| `--theme whiteboard` | Whiteboard | Educational, how-to, explainer |
| `--theme claude-theme` | Claude/Anthropic | Claude-related content |
| `--theme gemini-theme` | Gemini/Google | Google AI content |
| `--theme universal-ai` | Universal AI | Multi-model comparisons |
| `--theme alliance` | AllianceIgnite | Partnership/collab content |

Themes are also auto-detected from topic keywords — no flag needed.

---

## What You Get

Each `/social` call generates:

- **Tabbed HTML page** with 6 platform tabs
- **A/B content variants** per platform (2 hooks, 2 copies, different angles)
- **Theme-aware carousel preview** (Instagram)
- **Platform mockups** (LinkedIn post card, Twitter thread viewer, YouTube thumbnail, TikTok phone frame, Facebook post card)
- **Copy buttons** for every text block
- **Download buttons** per platform
- **Theme switcher** — change all 6 platform skins instantly
- **Reels / video scripts** for any requested platform (IG Reels, YouTube Shorts + long-form, TikTok)
- **Track B AI image prompts** (with `--images`) — ready-to-paste Gemini Nano Banana prompts at correct 2026 dimensions
- **Optional personal voice** — `voice-builder` learns your style; `image-prompt` designs AI visuals

### PNG Export

For pixel-perfect image exports:

```bash
pip install playwright && playwright install chromium
python scripts/export.py --all --slides 4 --file social-studio.html
```

Supports individual platforms: `--platform ig`, `--platform lk`, `--platform tw`, etc.

---

## Reading the HTML output

Every `/social` run produces **one self-contained HTML page**. Open it in a browser:

- **Tabs** across the top — one per platform (Instagram, LinkedIn, X, YouTube, TikTok, Facebook).
- **Copy button** on every text block — one click puts it on your clipboard.
- **A/B toggle** — switch between two angles (Variant A / Variant B).
- **Carousel** preview with ‹ › arrows; **Download** buttons per platform + Download All.

What each platform tab contains:

| Platform | Included in the HTML |
|----------|----------------------|
| Instagram | Caption A/B · 30 hashtags · carousel (cover→body→CTA) · Reel script · AI image prompt |
| LinkedIn | Post A/B · hashtags · 4:5 carousel |
| Twitter / X | 7-tweet thread (each copy-ready) |
| YouTube | **Title · description + chapters · SEO keywords · tags** · thumbnail text · thumbnail prompt · Short script · long-form outline |
| TikTok | 60s script · on-screen overlays · caption |
| Facebook | Post · image concept · hashtags |

See the full breakdown in the **[User Manual](USER_MANUAL.md)**, or open the
**[sample output](examples/sample-google-io-antigravity-2026.html)** (topic: *Google I/O 2026 / Antigravity 2.0*)
to click through a real, SEO-optimised example across all six channels.

---

## Plugin Structure

```
social-media-studio/
├── .claude-plugin/
│   ├── plugin.json          # Plugin manifest (loaded by Claude Code)
│   └── marketplace.json     # Marketplace registration
├── commands/
│   └── social.md            # /social command orchestration
├── skills/
│   ├── content-engine/
│   │   └── SKILL.md         # Research + copywriting + reels/video scripts
│   ├── visual-engine/
│   │   └── SKILL.md         # Track A — HTML/PNG rendering engine (7 themes)
│   ├── image-prompt/
│   │   └── SKILL.md         # Track B — Gemini Nano Banana prompt generator
│   └── voice-builder/
│       ├── SKILL.md         # Optional personal voice profile
│       └── references/
├── hooks/
│   └── hooks.json           # SessionStart brand preload
├── scripts/
│   └── export.py            # Playwright PNG exporter
├── brand.md                 # Brand context (edit this for your brand)
├── README.md
└── LICENSE
```

---

## Customizing Your Brand

Edit `brand.md` to set:

- **Handles** — per-platform handles (`HANDLE_IG`, `HANDLE_LK`, etc.)
- **Brand colors** — primary, accent, dark
- **Default CTA** — primary, secondary, urgency CTAs
- **Brand voice** — tone, style, words to avoid
- **Default theme** — which theme loads by default

Changes apply instantly — no plugin reload needed. The brand file is loaded fresh at every Claude Code session start via the `SessionStart` hook.

---

## How It Works

```
/social "your topic"
    │
    ├── Phase 1: Brand Load
    │     └─ Reads brand.md for colors, handles, voice
    │
    ├── Phase 2: Input Parse
    │     └─ Extracts topic, platforms, theme, A/B mode
    │
    ├── Phase 3: content-engine skill
    │     ├─ Web research (stats, angles, trending formats)
    │     ├─ 5 hook types → A/B pair selection
    │     ├─ Platform-native copy (AIDA/PAS/SPF frameworks)
    │     └─ Returns structured content JSON
    │
    ├── Phase 4: visual-engine skill (Track A)
    │     ├─ Theme resolution (auto-detect or explicit)
    │     ├─ 7-theme CSS system
    │     ├─ 6 platform mockups + formal carousel anatomy
    │     └─ Generates self-contained HTML (exports real PNGs)
    │
    ├── Phase 4B: image-prompt skill (Track B, with --images)
    │     └─ Ready-to-paste Gemini Nano Banana prompts (2026 dimensions)
    │
    └── Phase 5: Deliver
          └─ Summary + HTML file + sources + export commands
```

---

## Development

To contribute or fork:

```bash
git clone https://github.com/Anand195/social-media-studio.git
cd social-media-studio
# Edit skills, commands, or brand.md as needed
```

### Testing locally

1. Clone the repo
2. Add the local path as a plugin source in Claude Code
3. Run `/reload-plugins`
4. Test with `/social test topic`

---

## License

MIT — free to use, modify, and distribute.

---

## Related

- [User Manual](USER_MANUAL.md) — install, usage, and reading the HTML output
- [Sample output](examples/sample-google-io-antigravity-2026.html) — all 6 channels, real example
- [CHANGELOG](CHANGELOG.md) — v2.2 release notes and sources

- [Claude Code Plugins Documentation](https://docs.anthropic.com/en/docs/claude-code/plugins)
- [Caveman](https://github.com/juliusbrussee/caveman) — ultra-compressed communication mode
- [Superpowers](https://github.com/obra/superpowers) — development methodology for coding agents
