# Social Media Studio — Claude Code Plugin

Generate researched, branded, A/B-tested social media content for **6 platforms** in a single command. Works inside Claude Code.

One `/social [topic]` → research-backed copy for Instagram, LinkedIn, Twitter/X, YouTube, TikTok, and Facebook, rendered as a downloadable HTML page with **7 visual themes** and A/B variants.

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

### PNG Export

For pixel-perfect image exports:

```bash
pip install playwright && playwright install chromium
python scripts/export.py --all --slides 4 --file social-studio.html
```

Supports individual platforms: `--platform ig`, `--platform lk`, `--platform tw`, etc.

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
│   │   └── SKILL.md         # Research + copywriting engine
│   └── visual-engine/
│       └── SKILL.md         # HTML rendering engine (7 themes)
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
    ├── Phase 4: visual-engine skill
    │     ├─ Theme resolution (auto-detect or explicit)
    │     ├─ 7-theme CSS system
    │     ├─ 6 platform mockups with A/B toggle
    │     └─ Generates self-contained HTML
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

- [Claude Code Plugins Documentation](https://docs.anthropic.com/en/docs/claude-code/plugins)
- [Caveman](https://github.com/juliusbrussee/caveman) — ultra-compressed communication mode
- [Superpowers](https://github.com/obra/superpowers) — development methodology for coding agents
