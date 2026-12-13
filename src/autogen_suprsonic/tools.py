"""Async AutoGen / AG2 tool functions backed by one SUPRSONIC_API_KEY."""

from __future__ import annotations

import os
from typing import Any

import httpx

BASE_URL = "https://suprsonic.ai"
USER_AGENT = "autogen-suprsonic-cookbook/0.1.0"


async def _post(path: str, payload: dict[str, Any]) -> dict[str, Any]:
    key = os.environ.get("SUPRSONIC_API_KEY", "").strip()
    if not key:
        raise ValueError("Set SUPRSONIC_API_KEY (25 free credits at https://suprsonic.ai/get-api-key).")
    async with httpx.AsyncClient(timeout=45.0) as client:
        r = await client.post(
            f"{BASE_URL}{path}",
            headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json", "User-Agent": USER_AGENT},
            json=payload,
        )
        r.raise_for_status()
        return r.json()


async def suprsonic_search(query: str, mode: str = "serp", vertical: str = "web", num_results: int = 5) -> dict[str, Any]:
    """Search Google Web, News, Scholar, Shopping, or Maps via Suprsonic ($3/1k SERP)."""
    return await _post("/v1/search", {"query": query, "mode": mode, "vertical": vertical, "num_results": num_results})


async def suprsonic_scrape(url: str, mode: str = "fast") -> dict[str, Any]:
    """Scrape any URL to clean Markdown via Suprsonic ($1/1k fast, $5/1k JS)."""
    return await _post("/v1/scrape", {"url": url, "mode": mode, "output": "markdown"})


async def suprsonic_screenshot(url: str, full_page: bool = False) -> dict[str, Any]:
    """Capture a headless PNG screenshot of any webpage via Suprsonic ($15/1k)."""
    return await _post("/v1/screenshots/capture", {"url": url, "width": 1280, "height": 720, "full_page": full_page})


async def suprsonic_site_intel(domain: str, mode: str = "tech-stack") -> dict[str, Any]:
    """Inspect a domain's tech stack, WHOIS, and DNS via Suprsonic ($2/1k)."""
    return await _post("/v1/sites/intel", {"domain": domain, "mode": mode})


async def suprsonic_transcribe(audio_url: str, speaker_labels: bool = True) -> dict[str, Any]:
    """Transcribe audio or YouTube URLs with speaker labels via Suprsonic."""
    return await _post("/v1/audio/transcribe", {"audio_url": audio_url, "speaker_labels": speaker_labels})


async def suprsonic_tts(text: str, encoding: str = "mp3") -> dict[str, Any]:
    """Synthesize spoken MP3/WAV audio via Suprsonic TTS."""
    return await _post("/v1/speech/synthesize", {"text": text, "encoding": encoding})
