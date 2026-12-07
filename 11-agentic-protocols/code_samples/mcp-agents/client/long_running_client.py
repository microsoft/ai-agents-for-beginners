#!/usr/bin/env python3
"""Run the MCP server's progress-notification demo without interactive input."""

import argparse
import asyncio

from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client


async def run(server_url: str) -> None:
    async def show_progress(
        progress: float, total: float | None, message: str | None
    ) -> None:
        total_text = f"/{total:g}" if total is not None else ""
        print(f"{progress:g}{total_text}: {message or ''}")

    async with streamable_http_client(server_url) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()
            result = await session.call_tool(
                "long_running_agent", progress_callback=show_progress
            )
            for item in result.content:
                if hasattr(item, "text"):
                    print(item.text)


async def main() -> None:
    parser = argparse.ArgumentParser(description="Run the MCP progress demo")
    parser.add_argument("--url", default="http://127.0.0.1:8006/mcp")
    await run(parser.parse_args().url)


if __name__ == "__main__":
    asyncio.run(main())
