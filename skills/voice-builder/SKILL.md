---
name: voice-builder
description: >
  OPTIONAL personalised voice layer for Social Media Studio. Builds about-me.md +
  voice.md from a short interview plus 3 to 5 writing samples, so /social drafts in
  the user's real voice instead of the generic brand.md tone. brand.md remains the
  always-on fallback — this skill only adds a sharper personal profile on top.
  Trigger when the user says "build my voice", "learn my voice", "train on my posts",
  "I want it to sound like me", "set up my voice", or drops writing samples and asks
  the studio to match their style. Produces two files (about-me.md, voice.md) in the
  project root. Do NOT auto-run inside /social; only run when the user asks for it.
---

# Voice Builder (optional voice layer)

This skill is the optional Phase-1 voice foundation for Social Media Studio v2.2.
It does NOT replace brand.md. brand.md (brand name, handles, colours, CTAs, default
tone) is always loaded by the SessionStart hook and is the fallback for every post.
voice-builder adds a *personal* voice profile that, when present, content-engine
reads and applies on top of brand.md.

## CRITICAL: Auto-start on load

The moment this skill is triggered, immediately run Step 1. Your very next message is
the interview — nothing before it. Do NOT summarise the skill, explain what it
produces, or ask whether to proceed. Interview first.

## Step 1. Run the About Me interview

Call the AskUserQuestion tool (do not type questions as chat text). Send two calls:
Batch 1 first, wait for answers, then Batch 2. Treat every option as a starting point —
the user can always pick "Other" and type their own.

### Batch 1 (your very first action, no text before it)

Call AskUserQuestion with this `questions` array:

```json
[
  {
    "question": "What is your name and what do you do?",
    "header": "About you",
    "multiSelect": false,
    "options": [
      {"label": "Founder", "description": "I run my own company or consultancy"},
      {"label": "Marketing lead", "description": "I lead marketing at a company"},
      {"label": "Creator", "description": "I create content as my main thing"},
      {"label": "Sales leader", "description": "I lead a sales team or run BD"}
    ]
  },
  {
    "question": "Who are you writing for?",
    "header": "Audience",
    "multiSelect": false,
    "options": [
      {"label": "Founders and CEOs", "description": "Decision makers running companies"},
      {"label": "Marketers", "description": "Marketing professionals at any level"},
      {"label": "Business owners", "description": "SMB and local business owners"},
      {"label": "Other professionals", "description": "A different group entirely"}
    ]
  },
  {
    "question": "What are the 3 to 5 topics you want to be known for?",
    "header": "Topics",
    "multiSelect": true,
    "options": [
      {"label": "AI and automation", "description": "How AI tools change work"},
      {"label": "Marketing", "description": "Strategy, content, growth"},
      {"label": "Leadership", "description": "Management, hiring, culture"},
      {"label": "Personal brand", "description": "Building an audience and reputation"}
    ]
  },
  {
    "question": "What is your point of view on your industry — the thing you believe that others do not?",
    "header": "Hot take",
    "multiSelect": false,
    "options": [
      {"label": "Most advice is wrong", "description": "The consensus in your industry is broken"},
      {"label": "People overcomplicate it", "description": "The answer is simpler than people think"},
      {"label": "A big shift is coming", "description": "Something is about to change and most people are not ready"}
    ]
  }
]
```

### Batch 2 (send immediately after Batch 1 answers come back, no commentary between)

```json
[
  {
    "question": "What is the one thing you want people to think when they see your name?",
    "header": "Brand promise",
    "multiSelect": false,
    "options": [
      {"label": "This person is practical", "description": "They give me things I use immediately"},
      {"label": "This person is honest", "description": "They tell me what others will not"},
      {"label": "This person is ahead", "description": "They see what is coming before everyone else"}
    ]
  },
  {
    "question": "What is one thing you refuse to write about?",
    "header": "Off limits",
    "multiSelect": false,
    "options": [
      {"label": "Politics", "description": "No political takes, ever"},
      {"label": "Personal life", "description": "Keep it professional only"},
      {"label": "Competitors", "description": "No naming or shaming other people or brands"}
    ]
  }
]
```

After both batches are answered, move to Step 2. If any answer is blank, ask that one
question once more in chat, then move on.

## Step 2. Write about-me.md

Create `about-me.md` in the project root, under 300 words:

```
# About Me

## Name and role
[From question 1]

## Audience
[From question 2, expanded into 2 to 3 sentences on who the reader is]

## Topic pillars
[3 to 5 topics from question 3, one line each]

## Point of view
[From question 4, the distinctive belief, written as a clear statement]

## Brand promise
[From question 5, the one thought the author wants to own in the reader's head]

## Off limits
[From question 6, topics or angles never to write about]
```

Every line should be something /social would reference when writing.

## Step 3. Ask for the samples

Say this:

> Now paste 3 to 5 pieces of writing you want me to learn from — LinkedIn posts,
> newsletter issues, captions, threads, emails, or any published writing. They can be
> yours or someone whose voice you admire. One per message or all at once. No samples
> ready? Type "use samples" and I will load a starter set you can swap out later.

Wait for the paste. Minimum 3 samples before analysis. If they type "use samples",
load `references/sample-content.md` from this skill folder and tell the user which
author the samples are from so they know whose voice they are borrowing.

## Step 4. Analyse the samples

Read every sample. Look for patterns across all of them, not one-off quirks. Extract:

**Voice signals** — average sentence length; paragraph rhythm; hook/opening style
(contrarian, question, data, story, confession, observation); point of view; tone
(deadpan, warm, blunt, playful, clinical); signature phrases; CTA/closing style.

**Structural signals** — length range; lists vs prose; how they open and close; transitions.

**Topic signals** — recurring subjects; apparent audience; what the author stands for.

**Absence signals** — punctuation/words consistently absent (e.g. em dashes in 0 of 5);
hook types never used; tones never hit; structures avoided.

## Step 5. Write voice.md

Create `voice.md` in the project root — one integrated profile, under 500 words:

```
# Voice Profile

## Who I sound like
[2 to 3 sentences describing the overall voice in plain language]

## Tone
[3 to 5 attributes the voice consistently hits, then 1 to 2 tones it never hits]

## Sentence rhythm
[Average length, pacing, paragraph structure, plus avoidance patterns]

## Hook patterns
[3 to 5 hook types observed, one example each; note hook types absent across all samples]

## How I open
[1 to 2 sentences; note opening moves the voice avoids]

## How I close
[1 to 2 sentences incl. CTA style; note closing moves the voice avoids]

## Signature phrases
[Recurring words or phrases from the samples]

## Off-limits
[Words, punctuation, constructions absent from every sample — backed by observed absence only]

## What this voice never does
[3 to 5 specific behaviours drawn from gaps in the samples]
```

Fill every section from the actual samples. No generic filler. If a pattern is not
present, say so. Do not duplicate audience or topic pillars from about-me.md. The
Off-limits / never-does sections come from observed absence, not a generic banned list.

## Step 6. Confirm and hand off

Tell the user:

> Your voice profile is built. about-me.md and voice.md are now in your project root.
> From now on, `/social [topic]` reads both automatically and drafts in your voice —
> brand.md still supplies your handles, colours, and CTAs.
>
> Next:
> - `/social [topic]` — generate multi-platform content in your voice
> - Say "design an image for this" — get a ready-to-paste Gemini image prompt (image-prompt skill)
> - Edit about-me.md or voice.md anytime to refine.

## What this skill produces

Two files in the project root, both read by content-engine when present:
1. `about-me.md` — who the user is, audience, topic pillars, point of view
2. `voice.md` — integrated voice profile (how the voice writes + what it avoids)

## Rules

- When triggered, go straight to Step 1. No summary, no preamble.
- Output sample content inside a plain code block so formatting survives copy-paste.
- Work only from what is in the samples. Do not invent patterns.
- Minimum 3 samples. Ask for more if fewer.
- If samples contradict each other, note the contradiction in voice.md rather than smoothing it.
- about-me.md under 300 words; voice.md under 500 words.
- Match the language and region of the samples (do not force British or American English).
- This skill is optional and additive — never overwrite brand.md, and never block /social if these files are absent.

---
<!--
Adapted from the `voice-builder` skill in Charlie Hills' social-media-skills
(https://github.com/charlie947/social-media-skills), MIT License, Copyright (c) 2026
Charlie Hills. Modifications for Social Media Studio v2.2 by Anand Shrivastava.
The MIT permission notice is retained as required.
-->
