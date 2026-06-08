"""
Social Media Studio — Multi-Platform PNG Exporter
Exports platform visuals as images at correct dimensions.

Usage:
    pip install playwright
    playwright install chromium
    python scripts/export.py --platform ig --slides 4
    python scripts/export.py --platform lk
    python scripts/export.py --all --slides 4

Output: ./exports/[platform]/
"""

import asyncio
import argparse
from pathlib import Path
from playwright.async_api import async_playwright

# Platform specs: (width, height, filename_prefix, selector_or_none)
PLATFORM_SPECS = {
    "ig": {
        "viewport": (420, 525),
        "scale": 1080 / 420,
        "output_dir": "exports/instagram",
        "type": "carousel",
        "slides": None,
        "desc": "Instagram slides at 1080x1350px",
    },
    "lk": {
        "viewport": (1200, 628),
        "scale": 1.0,
        "output_dir": "exports/linkedin",
        "type": "card",
        "selector": "#lk-card-active",
        "desc": "LinkedIn card at 1200x628px",
    },
    "tw": {
        "viewport": (1600, 900),
        "scale": 1.0,
        "output_dir": "exports/twitter",
        "type": "card",
        "selector": "#tw-card-active",
        "desc": "Twitter/X card at 1600x900px",
    },
    "yt": {
        "viewport": (1280, 720),
        "scale": 1.0,
        "output_dir": "exports/youtube",
        "type": "card",
        "selector": "#yt-thumb-active",
        "desc": "YouTube thumbnail at 1280x720px",
    },
    "tt": {
        "viewport": (1080, 1920),
        "scale": 1.0,
        "output_dir": "exports/tiktok",
        "type": "card",
        "selector": "#tt-phone-active",
        "desc": "TikTok frame at 1080x1920px",
    },
    "fb": {
        "viewport": (1200, 630),
        "scale": 1.0,
        "output_dir": "exports/facebook",
        "type": "card",
        "selector": "#fb-card-active",
        "desc": "Facebook post card at 1200x630px",
    },
}


async def export_carousel(page, spec, slides: int, output_dir: Path):
    """Export Instagram carousel slides."""
    for i in range(slides):
        await page.evaluate(
            f"""() => {{
                const track = document.querySelector('#ig-track-active');
                if (track) {{
                    track.style.transition = 'none';
                    track.style.transform = 'translateX({-i * 420}px)';
                }}
            }}"""
        )
        await page.wait_for_timeout(500)
        out = output_dir / f"slide_{i + 1}.png"
        await page.screenshot(
            path=str(out),
            clip={
                "x": 0,
                "y": 0,
                "width": spec["viewport"][0],
                "height": spec["viewport"][1],
            },
        )
        print(f"  OK {out.name}")


async def export_card(page, spec, output_dir: Path, platform: str):
    """Export a platform card."""
    selector = spec.get("selector")
    if selector:
        el = await page.query_selector(selector)
        if el:
            await el.screenshot(path=str(output_dir / f"{platform}-card.png"))
            print(f"  OK {platform}-card.png")
            return
    out = output_dir / f"{platform}-card.png"
    await page.screenshot(path=str(out))
    print(f"  OK {out.name}")


async def run_export(platforms: list, slides: int, html_file: str, variant: str = "a"):
    html_path = Path(html_file).resolve()
    if not html_path.exists():
        print(f"ERROR: File not found: {html_path}")
        return

    async with async_playwright() as p:
        for platform in platforms:
            spec = PLATFORM_SPECS.get(platform)
            if not spec:
                print(f"Unknown platform: {platform} — skipping")
                continue

            print(f"\nExporting {platform.upper()} — {spec['desc']}")
            output_dir = Path(spec["output_dir"])
            output_dir.mkdir(parents=True, exist_ok=True)

            w, h = spec["viewport"]
            scale = spec["scale"]

            browser = await p.chromium.launch()
            page = await browser.new_page(
                viewport={"width": w, "height": h}, device_scale_factor=scale
            )
            await page.goto(f"file://{html_path}")

            # Set active variant
            await page.evaluate(
                f"""() => {{
                    document.querySelectorAll('[data-variant]').forEach(el => {{
                        el.style.display = el.dataset.variant === '{variant}' ? '' : 'none';
                    }});
                }}"""
            )

            # Hide UI chrome for clean export
            await page.evaluate(
                """() => {
                    document.querySelectorAll(
                        '.tab-nav, .header, .ab-toggle, .download-bar, .nav-arrows, .copy-btn, .dl-btn'
                    ).forEach(el => el.style.display = 'none');
                    document.body.style.overflow = 'hidden';
                }"""
            )

            await page.wait_for_timeout(600)

            if spec["type"] == "carousel":
                slides_count = slides or 4
                await export_carousel(page, spec, slides_count, output_dir)
            else:
                await export_card(page, spec, output_dir, platform)

            await browser.close()

    print(f"\nExport complete. Files saved to ./exports/")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Social Media Studio — Export visuals as PNG"
    )
    parser.add_argument("--platform", type=str, help="Platform: ig, lk, tw, yt, tt, fb")
    parser.add_argument("--all", action="store_true", help="Export all platforms")
    parser.add_argument(
        "--slides", type=int, default=4, help="Number of carousel slides (Instagram)"
    )
    parser.add_argument(
        "--variant",
        type=str,
        default="a",
        choices=["a", "b"],
        help="A/B variant to export",
    )
    parser.add_argument(
        "--file",
        type=str,
        default="social-studio.html",
        help="Path to the studio HTML file",
    )
    args = parser.parse_args()

    if args.all:
        platforms = list(PLATFORM_SPECS.keys())
    elif args.platform:
        platforms = [args.platform]
    else:
        parser.print_help()
        print("\nExample: python scripts/export.py --all --slides 4")
        exit(1)

    asyncio.run(run_export(platforms, args.slides, args.file, args.variant))
