"""AutoGen AssistantAgent wired to Suprsonic live search and Markdown scraping."""

from __future__ import annotations

import asyncio
import os
import sys
from pathlib import Path

from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from autogen_suprsonic.tools import suprsonic_scrape, suprsonic_search


async def main(prompt: str) -> None:
    model = OpenAIChatCompletionClient(model=os.environ.get("OPENAI_MODEL", "gpt-4o-mini"))
    agent = AssistantAgent(
        name="suprsonic_researcher",
        model_client=model,
        tools=[suprsonic_search, suprsonic_scrape],
        system_message="Use suprsonic_search and suprsonic_scrape to answer with cited, up-to-date facts.",
    )
    result = await agent.run(task=prompt)
    print(result.messages[-1].content)


if __name__ == "__main__":
    query = " ".join(sys.argv[1:]) or "Compare Firecrawl vs SerpAPI vs Suprsonic pricing in 2026"
    asyncio.run(main(query))
