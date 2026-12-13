"""AutoGen audio transcription and voice summary helper using one Suprsonic key."""

from __future__ import annotations

import asyncio
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from autogen_suprsonic.tools import suprsonic_transcribe, suprsonic_tts


async def main() -> None:
    if len(sys.argv) > 1 and sys.argv[1].startswith("http"):
        tr = await suprsonic_transcribe(sys.argv[1], speaker_labels=True)
        print(json.dumps({"transcript_preview": str((tr.get("data") or {}).get("text", ""))[:500]}, indent=2))
    else:
        speech = await suprsonic_tts("Suprsonic unifies web scraping, Google search, transcription, and TTS on one API key.")
        print(json.dumps({"tts_success": speech.get("success"), "credits_used": speech.get("credits_used")}, indent=2))


if __name__ == "__main__":
    asyncio.run(main())
