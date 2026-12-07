#!/usr/bin/env python3
"""Interactive MCP client for the long-running agent demo."""

import argparse
import asyncio

import mcp.types as types
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client
from rich.console import Console
from rich.panel import Panel

from .utils import cast_input_value

console = Console()


def display_tools(tools: list[types.Tool]) -> None:
    """Display available tools."""
    console.print("[bold]Available MCP tools:[/bold]")
    for tool in tools:
        console.print(f"  [cyan]{tool.name}[/cyan] — {tool.description or 'No description'}")
    console.print()


def extract_text_content(result: types.CallToolResult) -> str:
    """Extract text from a tool result."""
    return "\n".join(
        item.text for item in result.content if isinstance(item, types.TextContent)
    ) or "No text content available"


async def interactive_mode(server_url: str) -> None:
    """Connect to an MCP server and invoke tools interactively."""

    async def message_handler(message: types.ServerNotification | Exception) -> None:
        if isinstance(message, Exception):
            console.print(f"[red]MCP notification error: {message}[/red]")
        elif isinstance(message.root, types.LoggingMessageNotification):
            params = message.root.params
            console.print(f"[dim][{params.logger or 'server'}] {params.data}[/dim]")

    async def elicitation_callback(context, params) -> types.ElicitResult:
        console.print(f"\n[yellow]Server asks: {params.message}[/yellow]")
        while True:
            response = console.input("Accept? (y/n/details): ").strip().lower()
            if response in {"y", "yes"}:
                notes = console.input("Notes (optional): ").strip()
                return types.ElicitResult(
                    action="accept",
                    content={"confirm": True, "notes": notes or "Confirmed by user"},
                )
            if response in {"n", "no"}:
                return types.ElicitResult(action="decline")
            if response in {"d", "details"}:
                console.print(params.requested_schema)
            else:
                console.print("Enter y, n, or details.")

    async def progress_callback(
        progress: float, total: float | None, message: str | None
    ) -> None:
        if total is not None:
            console.print(f"[yellow]{progress:g}/{total:g} {message or ''}[/yellow]")
        else:
            console.print(f"[yellow]{progress:g} {message or ''}[/yellow]")

    console.print(Panel("[bold cyan]Interactive MCP Client[/bold cyan]", expand=False))
    try:
        async with streamable_http_client(server_url) as (read_stream, write_stream):
            async with ClientSession(
                read_stream,
                write_stream,
                message_handler=message_handler,
                elicitation_callback=elicitation_callback,
            ) as session:
                server = await session.initialize()
                console.print(
                    f"[green]Connected to {server.server_info.name} "
                    f"(MCP {server.protocol_version})[/green]"
                )
                tools = (await session.list_tools()).tools
                tool_by_name = {tool.name: tool for tool in tools}
                display_tools(tools)
                console.print("Commands: tool name, list, help, quit")

                while True:
                    command = console.input("\n[bold blue]> [/bold blue]").strip()
                    if command.lower() in {"quit", "exit", "q"}:
                        return
                    if command.lower() in {"list", "l"}:
                        display_tools(tools)
                        continue
                    if command.lower() in {"help", "h"}:
                        console.print("Enter a listed tool name, list, or quit.")
                        continue

                    tool = tool_by_name.get(command)
                    if tool is None:
                        console.print(f"[red]Unknown tool: {command}[/red]")
                        continue

                    schema = tool.input_schema or {}
                    args = {}
                    for prop_name, prop_info in schema.get("properties", {}).items():
                        required = prop_name in schema.get("required", [])
                        default = prop_info.get("default")
                        prompt = f"{prop_name}"
                        if prop_info.get("description"):
                            prompt += f" ({prop_info['description']})"
                        if default is not None:
                            prompt += f" [default: {default}]"
                        value = console.input(f"{prompt}: ").strip()
                        if value:
                            try:
                                args[prop_name] = cast_input_value(value, prop_info)
                            except ValueError as error:
                                console.print(f"[red]{error}[/red]")
                                break
                        elif required and default is None:
                            console.print(f"[red]{prop_name} is required.[/red]")
                            break
                    else:
                        try:
                            result = await session.call_tool(
                                command, args, progress_callback=progress_callback
                            )
                            if result.is_error:
                                console.print("[red]Tool returned an error.[/red]")
                            console.print(extract_text_content(result))
                        except Exception as error:
                            console.print(f"[red]Tool call failed: {error}[/red]")
    except Exception as error:
        console.print(f"[red]MCP connection failed: {error}[/red]")
        raise


async def main() -> None:
    parser = argparse.ArgumentParser(description="Interactive MCP client")
    parser.add_argument("--url", default="http://127.0.0.1:8006/mcp")
    args = parser.parse_args()
    await interactive_mode(args.url)


if __name__ == "__main__":
    asyncio.run(main())
