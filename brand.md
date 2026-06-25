# Brand Context
# Loaded at every session start by the SessionStart hook.
# Edit this file to update branding across all platforms instantly.
# This is a TEMPLATE — fill in your own values. /social and the image skills read it.

## Identity
BRAND_NAME:     Your Brand
TAGLINE:        Your Tagline
HANDLE_IG:      @yourhandle
HANDLE_TW:      @yourhandle
HANDLE_LK:      Your Brand Name
HANDLE_TT:      @yourhandle
HANDLE_YT:      Your Brand
HANDLE_FB:      Your Brand Name
LOGO_TEXT:      Your Brand
LOGO_ICON:      ✦
LOCATION:       Your City, Country
WEBSITE:        yourwebsite.com

## Identity Mode (drives the carousel CTA slide + image prompts)
# company  → CTA slide and image prompts use LOGO_TEXT + LOGO_ICON (or LOGO_IMAGE if set)
# personal → CTA slide and image prompts use PERSON_NAME + PROFILE_IMAGE (a head-shot)
IDENTITY_MODE:  company
# Options: company | personal
LOGO_IMAGE:     # optional path/URL to a logo PNG with transparent background
PERSON_NAME:    Your Name
PERSON_TITLE:   Founder, Your Brand
PROFILE_IMAGE:  # optional path/URL to a square head-shot for personal carousels

## Default CTA Options
CTA_PRIMARY:    DM "KEYWORD" to get started
CTA_SECONDARY:  Book a free consultation → yourwebsite.com/consult
CTA_SOFT:       Follow for weekly insights
CTA_URGENCY:    Limited availability this month

## Brand Voice
TONE:           Professional + Approachable
STYLE:          Data-driven, specific, actionable
AVOID:          "Excited to share", generic buzzwords
ALWAYS:         Context-specific examples when possible

## Core Brand Colors (DEFAULT THEME)
PRIMARY:        #F37021
ACCENT:         #1D8A17
DARK:           #1B2A38
SECONDARY_TEXT: #4A5568
BG_LIGHT:       #F8FAFC
WHITE:          #FFFFFF

## Active Theme
DEFAULT_THEME:  scaleyukti
# Options: scaleyukti | webwave | whiteboard | claude-theme | gemini-theme | universal-ai | alliance

## Override Handle Rule
# If the user specifies a handle override in the /social command (e.g., "as BrandName"),
# that handle takes precedence for that session only.

## Voice Layer (optional)
# If about-me.md and voice.md exist in the project root (built by the voice-builder skill),
# content-engine reads them and applies that personal voice ON TOP of the tone above.
# brand.md always remains the fallback when those files are absent.
