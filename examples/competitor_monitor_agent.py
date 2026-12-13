"""AutoGen competitor monitoring pipeline (Markdown scrape + PNG screenshot + tech stack)."""

from __future__ import annotations

import asyncio
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from autogen_suprsonic.tools import suprsonic_scrape, suprsonic_screenshot, suprsonic_site_intel


async def audit_competitor(url: str, domain: str) -> dict:
    page, shot, stack = await asyncio.gather(
        suprsonic_scrape(url, mode="fast"),
        suprsonic_screenshot(url, full_page=False),
        suprsonic_site_intel(domain, mode="tech-stack"),
    )
    return {
        "url": url,
        "title": (page.get("data") or {}).get("title"),
        "screenshot_ready": bool((shot.get("data") or {}).get("url") or (shot.get("data") or {}).get("image_url")),
        "tech_stack": (stack.get("data") or {}),
    }


if __name__ == "__main__":
    target_url = sys.argv[1] if len(sys.argv) > 1 else "https://suprsonic.ai/plans"
    target_domain = sys.argv[2] if len(sys.argv) > 2 else "suprsonic.ai"
    print(json.dumps(asyncio.run(audit_competitor(target_url, target_domain)), indent=2, default=str))
