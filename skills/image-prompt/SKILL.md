---
name: image-prompt
description: >
  Track B of Social Media Studio's image system. Turns a post, topic, or single line into
  a ready-to-paste Gemini (Nano Banana) image-generation prompt — the user pastes it into
  Gemini / Google AI Studio with image generation on and gets the final image themselves.
  Use this for photographic, illustrative, whiteboard, hero, quote-graphic, carousel-slide,
  and YouTube-thumbnail imagery. Trigger when the user says "image prompt", "design an image",
  "make a graphic / carousel art / thumbnail", "nano banana prompt", "gemini image", or runs
  /social --images. For brand-exact structured graphics that need NO external tool, use the
  visual-engine HTML renderer (Track A) instead.
---

# Image Prompt — Gemini (Nano Banana) Prompt Generator

You produce ready-to-paste image-generation prompts. You do NOT generate the image
yourself and you do NOT call any image API. The output is a prompt the user runs in
Gemini / Google AI Studio. This keeps the plugin install-free (no Google API key) and
lets the user iterate before spending generation credits.

Prompts target Google's current image models — **Nano Banana Pro (Gemini 3 Pro Image)**
and **Nano Banana 2 (Gemini 3.1 Flash Image)** — which render legible in-image text and
follow narrative, "creative-director" briefs rather than keyword lists.

## CRITICAL: Auto-start on load
When triggered, go straight to Step 1. No summary, no "here is what this does". If you
already have the post/topic from context, skip straight to building the brief.

## Step 1. Gather what you need
Collect (reuse anything already in the conversation or brand.md — do not re-ask):
- The content: the post text, topic, quote, or per-slide points.
- Platform + purpose → sets aspect ratio (see Step 2 table).
- Visual type: photographic | illustration | whiteboard | branded-graphic | quote | thumbnail | carousel.
- Brand: PRIMARY / ACCENT / DARK hex, fonts, IDENTITY_MODE (company logo vs personal head-shot) from brand.md or brand-kit.md.
- Exact on-image text (headline, stat, CTA, handle) — keep it short and final.

If a brand-kit.md exists in the project, its hex codes and typography override brand.md.

## Step 2. Lock the platform spec (2026 dimensions)

| Platform / use | Aspect | Pixels | Notes |
|---|---|---|---|
| Instagram feed (default) | 4:5 | 1080 x 1350 | Portrait is the default after Instagram's Jan 2026 grid update — most screen space |
| Instagram square | 1:1 | 1080 x 1080 | Multi-image grids |
| Instagram Story / Reel cover | 9:16 | 1080 x 1920 | Keep text in the centre third (UI overlaps top/bottom) |
| LinkedIn feed (vertical) | 4:5 | 1080 x 1350 | Vertical owns the LinkedIn feed; carousels use this |
| LinkedIn link preview | 1.91:1 | 1200 x 627 | Shared-link cards only |
| X / Twitter | 16:9 | 1600 x 900 | Also 1:1 1080 x 1080 for multi-image |
| YouTube thumbnail | 16:9 | 1280 x 720 | Bold 3-5 word text, high contrast, clear focal face |
| YouTube Short / Reel | 9:16 | 1080 x 1920 | Vertical |
| Facebook feed | 4:5 | 1080 x 1350 | Warm, relatable beats corporate stock |
| TikTok | 9:16 | 1080 x 1920 | Bold high-contrast hook |
| Pinterest | 2:3 | 1000 x 1500 | Information-rich with text overlay |

Default for a "carousel" with no platform stated: 4:5, 1080 x 1350 per slide.
State the aspect ratio IN the prompt and describe the format (e.g. "a vertical 4:5 social
post"); the user upscales to 2K/4K with the in-product resolution dropdown.

## Step 3. Build the prompt with the official formula

Write the prompt as **full descriptive sentences**, not comma-separated keywords. Use
Google's text-to-image formula:

> **[Subject] + [Action] + [Location / context] + [Composition] + [Style]**

Cover these elements explicitly when relevant: Subject, Composition/framing, Action,
Location, Style/aesthetic, and (for edits) Editing instructions.

Rules that materially change output quality:
1. **Start with a strong verb** stating the operation: "Create...", "Generate...", "Design a...".
2. **Be specific** on subject, lighting, and composition. Direct it like a cinematographer
   when photographic: camera/lens ("low-angle, shallow depth of field f/1.8"), lighting
   ("soft three-point studio light", "golden-hour backlighting"), colour grading.
3. **Use positive framing** — describe what you want, never what you don't.
   Say "an empty, uncluttered background", not "no clutter, no logos".
4. **Render text by quoting it exactly** and naming the font/weight/colour:
   e.g. the headline "AUTOMATE OR FALL BEHIND" in a bold, white, condensed sans-serif at the top.
5. **Aspect ratio + format** stated in the prompt (from Step 2).
6. **Diagrams/infographics**: add an accuracy constraint — "a clean, factually accurate
   infographic layout" — and keep total on-image words low (<= 40) so text stays legible.
7. **Brand**: name the exact hex colours and the typography style. For the identity badge,
   use the company logo/name (IDENTITY_MODE company) or a personal head-shot + name
   (IDENTITY_MODE personal). Only include a logo if the user supplied one.

### Text-first workflow (state this to the user for text-heavy images)
Gemini renders in-image text best when you first settle the exact wording, THEN ask for
the image. Tell the user: "Confirm the on-image text first, then paste the prompt." Keep
headlines short; long paragraphs degrade text rendering.

### Output template (single image)
Output the finished prompt in its own code block, ready to paste:

```
Create a [visual type] as a [aspect, e.g. vertical 4:5] social image at [pixels].

Subject & scene: [who/what, what they are doing, where — full sentences].
Composition: [framing, focal point, where text sits].
Style: [aesthetic, e.g. clean modern editorial / photorealistic / hand-drawn whiteboard],
lighting and colour: [direction]. Brand palette: background [HEX], primary [HEX], accent [HEX].
On-image text: render "[exact headline]" in a [weight/colour] [font style] at the [position];
[render "[stat or subhead]" ...]. Keep total text under 40 words and perfectly legible.
[Identity: include the "[BRAND_NAME]" logo / a head-shot of [PERSON_NAME] bottom-left, small.]
Avoid: [positively-framed constraint, e.g. keep the background clean and uncluttered].
```

## Step 4. Carousels — one prompt per slide
For a carousel, output one numbered prompt per slide, each in its own code block, sharing
an IDENTICAL brand-style block so the set looks like one cohesive carousel.

- Format: 4:5, 1080 x 1350 per slide. 5-8 slides total.
- Slide 1 (Cover): big hook headline, full-bleed brand background, handle small, visually
  DISTINCT from body slides. No body paragraph.
- Slides 2..(N-1) (Body): one idea each, <= 15 words on-image, icon or number + headline +
  short body. Handle in the footer of every slide.
- Slide N (CTA): single CTA, the handle, and the identity badge (company logo OR personal
  head-shot per IDENTITY_MODE). Visually distinct background.
- Keep the same palette, fonts, layout grid, and margins across every slide prompt.

Tell the user: "Paste each prompt into a new Gemini chat with image generation on (Nano
Banana). Generate slides one at a time so the style stays consistent."

## Step 5. Offer the next move
After output, offer: regenerate a slide, switch platform/aspect, or hand back to
visual-engine (Track A) for an instant brand-exact PNG with no external tool.

## Rules
- Output is a prompt to paste, never a claim that an image was generated.
- Full sentences, creative-director style — never a comma-separated keyword list.
- Positive framing only. Quote exact on-image text. State aspect ratio and pixels.
- Keep on-image text short (headlines; <= 40 words total per image) for legible rendering.
- Use the brand's exact hex codes and IDENTITY_MODE. Only add a logo the user provided.
- Never invent statistics or claims for the image text; reuse the verified copy from content-engine.

---
<!--
Prompt structure and text-rendering rules grounded in Google's official guidance:
- Google DeepMind, "How to create effective image prompts with Gemini Image"
  https://deepmind.google/models/gemini-image/prompt-guide/
- Google Cloud, "The ultimate Nano Banana prompting guide" (Mar 2026)
  https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-nano-banana
- Google, "7 tips to get the most out of Nano Banana Pro" (Nov 2025)
  https://blog.google/products-and-platforms/products/gemini/prompting-tips-nano-banana-pro/
2026 platform dimensions cross-checked against Hootsuite and Buffer social-image-size guides.
Pattern inspiration: Charlie Hills' gemini-carousel / gemini-infographic skills (MIT).
-->
