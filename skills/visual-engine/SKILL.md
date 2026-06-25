---
name: visual-engine
description: >
  Internal skill invoked by the /social command after content-engine completes.
  Renders the structured content object into a fully self-contained, multi-tab
  HTML file with 7 brand themes, A/B toggle, platform mockups, and download buttons.
  Do NOT invoke directly — called by the /social command pipeline.
---

# Visual Engine — Multi-Platform HTML Renderer

You receive a structured content object from content-engine + a theme identifier + brand colors.
You generate ONE self-contained HTML file. Nothing else.

> **This is Track A of the image system** — brand-exact structured graphics (carousels,
> cards, mockups) rendered in HTML/CSS and exported to real PNGs via export.py, with NO
> external tool or API key. For photographic / illustrative / whiteboard / hero / thumbnail
> imagery, the /social pipeline routes to the **image-prompt skill (Track B)** instead,
> which outputs a ready-to-paste Gemini prompt. Do not fake photographic AI art in HTML.

---

## STEP 1 — THEME RESOLUTION

Read the theme from the command input. Apply the correct design system:

### T1 — Default Brand Theme
```
PRIMARY:         From brand.md PRIMARY
ACCENT:          From brand.md ACCENT
DARK:            From brand.md DARK
CARD_BG:         #FFFFFF
SLIDE_BG:        From brand.md BG_LIGHT
CARD_BORDER:     3px solid [PRIMARY]
CARD_SHADOW:     8px 8px 0px [PRIMARY darkened]
CARD_RADIUS:     20px
HEADLINE_COLOR:  From brand.md DARK
BODY_COLOR:      From brand.md SECONDARY_TEXT
ACCENT_COLOR:    From brand.md ACCENT
FONT_HEADLINE:   'Fredoka One', cursive
FONT_BODY:       'DM Sans', sans-serif
CTA_SLIDE_BG:    From brand.md PRIMARY
CTA_TEXT_COLOR:  #FFFFFF
BRANDING_BADGE:  Brand name in DARK background, white text
```

### T2 — Webwave Purple (trigger: "purple" OR "--theme webwave")
```
PRIMARY:         #6B21E8
ACCENT:          #7C3AED
DARK:            #3B1A6E
CARD_BG:         #EDE0FF
SLIDE_BG:        #C9A8F0
CARD_BORDER:     3px solid #6B21E8
CARD_SHADOW:     10px 10px 0px #7C3AED
CARD_RADIUS:     24px
HEADLINE_COLOR:  #6B21E8
BODY_COLOR:      #3B1A6E
FONT_HEADLINE:   'Fredoka One', cursive
FONT_BODY:       'DM Sans', sans-serif
CTA_SLIDE_BG:    #6B21E8
```

### T3 — Whiteboard (trigger: "whiteboard" OR "explainer" OR "how does" OR "--theme whiteboard")
```
PRIMARY:         #1B2A38
ACCENT:          Brand PRIMARY color (for underlining, highlights)
DARK:            #1B2A38
CARD_BG:         #FFFFFF
SLIDE_BG:        #FFFFFF
CARD_BORDER:     3px solid #1B2A38 (with SVG sketchy filter)
CARD_SHADOW:     4px 4px 0px rgba(27,42,56,0.3)
CARD_RADIUS:     4px
HEADLINE_COLOR:  #1B2A38
BODY_COLOR:      #1B2A38
FONT_HEADLINE:   'Caveat', cursive (hand-drawn marker font)
FONT_BODY:       'Caveat', cursive
SKETCHY_BORDER:  Use SVG feTurbulence filter for rough edges
CTA_SLIDE_BG:    #1B2A38
MARKER_UNDERLINE: text-decoration: underline; text-decoration-color: [ACCENT]; text-decoration-thickness: 3px
CARD_ROTATION:   slight random rotation -1deg to +1deg per card
```

### T4 — Claude / Anthropic Theme (trigger: "claude" OR "anthropic" in topic)
```
PRIMARY:         #C96843 (Terracotta)
ACCENT:          #8B5E3C (Warm Brown)
DARK:            #3D2314
CARD_BG:         #FAF3EC (Sand Cream)
SLIDE_BG:        #FAF3EC
CARD_BORDER:     2px solid #C96843
CARD_SHADOW:     6px 6px 0px rgba(201,104,67,0.3)
CARD_RADIUS:     16px
HEADLINE_COLOR:  #3D2314
BODY_COLOR:      #6B4226
FONT_HEADLINE:   'Fredoka One', cursive
FONT_BODY:       'DM Sans', sans-serif
CTA_SLIDE_BG:    #C96843
AESTHETIC:       Warm editorial, clay-earth tones, minimal
```

### T5 — Gemini / Google AI Theme (trigger: "gemini" OR "google ai" in topic)
```
PRIMARY:         #1A73E8 (Google Blue)
ACCENT:          #7C4DFF (Google Violet)
THIRD:           #34A853 (Google Green)
FOURTH:          #EA4335 (Google Red)
CARD_BG:         #FFFFFF
SLIDE_BG:        #F8F9FA
CARD_BORDER:     2px solid #1A73E8
CARD_SHADOW:     0px 4px 20px rgba(26,115,232,0.15) (soft — Google material style)
CARD_RADIUS:     24px (Google pill radius)
HEADLINE_COLOR:  #202124
BODY_COLOR:      #5F6368
FONT_HEADLINE:   'DM Sans', sans-serif
FONT_BODY:       'DM Sans', sans-serif
GRADIENT_ACCENT: linear-gradient(135deg, #1A73E8, #7C4DFF)
CTA_SLIDE_BG:    linear-gradient(135deg, #1A73E8, #7C4DFF)
AESTHETIC:       Material Design 3, clean, spacious, blue-violet accent
```

### T6 — Universal AI Theme (trigger: 3+ AI model names OR "all AI" OR "compare models")
```
PRIMARY:         #C9A96E (Warm Gold)
ACCENT:          #8B7355 (Aged Tan)
DARK:            #3D3020
CARD_BG:         #FFFDF7 (Warm White)
SLIDE_BG:        #FBF7F0 (Cream)
CARD_BORDER:     2px solid #C9A96E
CARD_SHADOW:     6px 6px 0px rgba(201,169,110,0.35)
CARD_RADIUS:     18px
HEADLINE_COLOR:  #3D3020
BODY_COLOR:      #6B5B3E
FONT_HEADLINE:   'Fredoka One', cursive
FONT_BODY:       'DM Sans', sans-serif
INFOGRAPHIC_STYLE: comparison tables, icon rows, side-by-side panels
CTA_SLIDE_BG:    #C9A96E
AESTHETIC:       Premium cream, gold accents, works with any AI brand color
```

### T7 — AllianceIgnite (trigger: "teal" OR "alliance" OR "--theme alliance")
```
PRIMARY:         #D97B2A (Warm Amber)
ACCENT:          #2E7B75 (Deep Teal)
CARD_BG:         #F5ECD7
SLIDE_BG:        #4AA8A0
CARD_BORDER:     3px solid #1A1A1A
CARD_SHADOW:     10px 10px 0px #2E7B75
CARD_RADIUS:     20px
HEADLINE_COLOR:  #D97B2A
BODY_COLOR:      #2A2A2A
FONT_HEADLINE:   'Fredoka One', cursive
FONT_BODY:       'DM Sans', sans-serif
CTA_SLIDE_BG:    #1A1A1A
```

---

## STEP 2 — HTML GENERATION SPECS

Generate a single self-contained HTML file. Embed ALL CSS and JS inline.
No external JS libraries. Google Fonts CDN only.

### Required Google Fonts (load all — used across themes):
```html
<link href="https://fonts.googleapis.com/css2?family=Fredoka+One&family=DM+Sans:wght@400;500;600&family=Caveat:wght@400;600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
```

### File structure:
```
<head>: fonts + all CSS for all 7 themes via [data-theme] attribute
<body>:
  ├── Header bar (logo + topic + theme switcher 7 pills + download-all button)
  ├── Tab nav (6 platform tabs with brand color dots)
  ├── Tab content × 6:
  │   ├── Content panel (A/B toggle header + variant A + variant B sections)
  │   └── Visual panel (theme-aware mockup + download card button)
  └── Scripts (tab switch, theme switch, carousel, copy, all download functions)
```

---

## STEP 3 — PER-PLATFORM VISUAL SPECS

### INSTAGRAM / LINKEDIN — Carousel Component (formal anatomy)
- Frame: 420px × 525px (exports 1080×1350px at 2.571× scale = 4:5, the 2026 feed default for IG & LinkedIn)
- Slide count: 5-8 total (1 cover + 3-6 body + 1 CTA). Do not exceed 8.
- Apply the active theme's design system identically to ALL slides so the set reads as one carousel.
- Slide 1 — COVER: full-background hook headline, no card, big headline font. Handle small in a corner.
  Visually DISTINCT from body slides.
- Slides 2..(N-1) — BODY: one idea per slide, <= 15 words on-card. Card on background with
  icon/number + headline + short body. Brand handle in the footer of EVERY body slide.
- Slide N — CTA: full-background CTA text + handle + identity badge. Visually distinct.
  Identity badge follows brand.md IDENTITY_MODE:
    • company  → LOGO_TEXT + LOGO_ICON (or LOGO_IMAGE if provided)
    • personal → PERSON_NAME + PROFILE_IMAGE head-shot (or initials avatar if no image)
- Progress bar: bottom of every slide. Navigation: ‹ › buttons below + slide counter.
- TWO carousels rendered: Variant A + Variant B, toggled via A/B buttons above the visual panel.
- Download button: "⬇ Download Carousel HTML" → JS Blob download of the standalone carousel.

### LINKEDIN — Post Card (1200×628px proportioned)
- White card mockup in LinkedIn style
- Header: avatar circle (brand initials in brand primary color) + brand name + tagline
- Post body: formatted post text with line breaks
- Footer: like/comment/repost buttons (visual only)
- A/B toggle: two cards stacked, toggle visibility
- Download: "⬇ Download Card HTML" at 1200×628px

### TWITTER / X — Thread Viewer
- Dark background (#14171A)
- Thread cards stacked vertically
- Each tweet: avatar + handle + tweet text + engagement row
- Thread connector line between tweets
- A/B toggle: switches entire thread
- Download: "⬇ Download Thread Card" (first tweet as 1600×900 card)

### YOUTUBE — Thumbnail + Description
- Thumbnail: 16:9 frame, theme-colored background, bold overlay text (3-4 words)
- Channel info below thumbnail
- Description box: formatted, scrollable
- Tags displayed as chips
- A/B: two title + thumbnail pairs shown side by side
- Download: "⬇ Download Thumbnail HTML" at 1280×720px proportioned

### TIKTOK — Phone Frame Mockup
- Vertical 9:16 phone frame (220px wide, auto height)
- TikTok UI chrome: username, caption, hashtags, action buttons (like/comment/share)
- Hook text as overlay inside phone
- Script shown below phone (toggle: show script / show caption only)
- A/B toggle: switches between two hook variants in the phone frame
- Download: "⬇ Download Caption" (text only blob download)

### FACEBOOK — Post Card
- White card, rounded corners
- Profile: avatar + brand name + location/date
- Post body text + image placeholder
- Reaction bar at bottom
- A/B toggle: two post variants
- Download: "⬇ Download Post Card HTML"

---

## STEP 4 — THEME SWITCHER

Render a row of 7 theme pill buttons in the header.
On click: `document.body.dataset.theme = 'theme-id'`

All CSS uses `[data-theme="..."]` attribute selectors on `body` or `:root`.
Switching theme instantly re-skins ALL 6 platform visuals simultaneously.

---

## STEP 5 — A/B TOGGLE SYSTEM

Each platform tab has a toggle header with buttons for each variant.
Toggle logic:
- Text content panel switches between Variant A and B copy
- Visual mockup switches between Variant A and B design
- Copy buttons copy whichever variant is currently active
- Both variants always accessible — never hidden in source, just visibility toggled

---

## STEP 6 — DOWNLOAD SYSTEM

### Full Page Download (top-right button):
```javascript
function downloadPage() {
  const html = '<!DOCTYPE html>' + document.documentElement.outerHTML;
  triggerDownload(html, 'social-studio-[topic].html');
}
```

### Carousel HTML Download (Instagram tab):
- Extracts just the active carousel (Variant A or B based on current toggle)
- Wraps in minimal standalone HTML with same fonts and CSS

### Platform Card Downloads (per tab):
- Extracts the visual mockup HTML for that platform
- Sets correct viewport dimensions for that platform in the file

### PNG Export Quick-Commands (collapsible panel in each tab):
```
pip install playwright && playwright install chromium
python export.py --platform ig --slides 4
python export.py --platform lk
```

---

## STEP 7 — OUTPUT DELIVERY

1. Generate the complete HTML (never truncate — it must be fully functional)
2. Save to the output path
3. Return "FILE_READY" signal to the /social command for present_files step
4. Do NOT show raw HTML in chat — only the file reference

---

## ABSOLUTE RULES

| ✅ DO | ❌ NEVER |
|---|---|
| Keep carousel frame at 420×525px exactly | Change the carousel frame dimensions |
| Use Caveat font ONLY for Whiteboard theme | Use Caveat in other themes |
| Use Gemini theme's soft shadow, not hard offset | Apply neo-brutalist shadow to Gemini theme |
| Load all 7 theme CSS even if only 1 used | Only include active theme CSS |
| Both A/B variants always in HTML source | Delete inactive variant from HTML |
| Apply active theme to ALL 6 platform mockups | Apply theme only to carousel |
| Brand handle from brand.md unless overridden | Hardcode a handle |
| Carousel/feed graphics at 4:5 (1080×1350) — 2026 default | Use 1:1 square as the carousel default |
| CTA-slide identity badge follows brand.md IDENTITY_MODE | Mix company logo and personal head-shot |
| Hand photographic/AI art to image-prompt (Track B) | Fake photoreal imagery in HTML/CSS |
| Embed all scripts inline | Use external JS libraries |
| Use `onerror="this.style.display='none'"` on web images | Let broken images break layout |
