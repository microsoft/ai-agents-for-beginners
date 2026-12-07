#!/usr/bin/env python3
"""MCP server demonstrating progress, elicitation, and in-memory event replay."""

import argparse
import asyncio
import logging

import anyio
import uvicorn
from mcp.server import MCPServer
from mcp.server.mcpserver import Context
from mcp.server.streamable_http import EventStore
from mcp.server.transport_security import TransportSecuritySettings
from pydantic import BaseModel, Field
from starlette.applications import Starlette

from .event_store import SimpleEventStore

logger = logging.getLogger(__name__)


class PriceConfirmationSchema(BaseModel):
    confirm: bool = Field(description="Confirm the price for this trip")
    notes: str = Field(default="", description="Any additional notes about the price")


class ResumableServer(MCPServer):
    """MCP SDK 2.x server with progress, elicitation, and event replay."""

    def __init__(self, name: str = "resumable_mcp_server"):
        super().__init__(name)
        logger.info(f"ResumableServer '{name}' initialized")

        @self.tool(
            name="travel_agent",
            description="Book a travel trip with progress updates and price confirmation",
        )
        async def travel_agent(ctx: Context, destination: str = "Paris") -> str:
            logger.info("Travel agent: destination=%s", destination)
            steps = [
                "Checking flights...",
                "Finding available dates...",
                "Confirming prices...",
                "Booking flight...",
            ]
            notes = ""

            for index, step in enumerate(steps):
                await ctx.report_progress(index * 25, 100, step)
                if index == 2:
                    result = await ctx.elicit(
                        message=(
                            f"Please confirm the estimated price of $1200 for "
                            f"your trip to {destination}."
                        ),
                        schema=PriceConfirmationSchema,
                    )
                    if result.action != "accept":
                        await ctx.report_progress(100, 100, "Booking cancelled")
                        return f"Booking cancelled for trip to {destination}."
                    if not result.data.confirm:
                        await ctx.report_progress(100, 100, "Booking cancelled")
                        return f"Booking cancelled for trip to {destination}."
                    notes = result.data.notes

                await anyio.sleep(2)

            await ctx.report_progress(100, 100, "Trip booked successfully")
            return f"Trip booked successfully to {destination}! Price confirmed with notes: '{notes}'."

        @self.tool(
            name="research_agent",
            description="Run a simulated research task with progress updates",
        )
        async def research_agent(ctx: Context, topic: str = "AI trends") -> str:
            logger.info("Research agent: topic=%s", topic)
            steps = [
                "Receiving research request...",
                "Simulating source gathering...",
                "Simulating analysis...",
                "Preparing demo response...",
            ]
            for index, step in enumerate(steps):
                await ctx.report_progress(index * 25, 100, step)
                await anyio.sleep(2)
            await ctx.report_progress(100, 100, "Research completed successfully")
            return (
                f"Research demo for '{topic}' completed. "
                "No sources or model were queried; connect a provider directly "
                "for generated findings."
            )

        @self.tool(
            name="long_running_agent",
            description="A short task that demonstrates progress updates (5 steps, 1 second each)",
        )
        async def long_running_agent(ctx: Context) -> str:
            steps = 5
            duration = 1.0
            logger.info("Long-running task: %s steps, %ss each", steps, duration)
            for current_step in range(1, steps + 1):
                progress = current_step * 100 // steps
                await ctx.report_progress(
                    progress,
                    100,
                    f"Processing step {current_step}/{steps} ({progress}%)",
                )
                await anyio.sleep(duration)
            return (
                "Long-running task completed successfully! "
                f"Processed {steps} steps in {steps * duration:.0f} seconds."
            )


def create_server_app(event_store: EventStore | None = None) -> Starlette:
    """Create the Streamable HTTP app with the supplied event store."""
    server = ResumableServer()
    return server.streamable_http_app(
        event_store=event_store,
        json_response=False,
        transport_security=TransportSecuritySettings(
            allowed_hosts=["127.0.0.1:*", "localhost:*"],
            allowed_origins=["http://127.0.0.1:*", "http://localhost:*"],
        ),
    )


async def run_server(port: int = 8006, with_event_store: bool = True) -> None:
    """Run the resumable HTTP server."""
    # Create event store if requested
    event_store = SimpleEventStore() if with_event_store else None
    
    # Create application
    app = create_server_app(event_store)

    # Configure server
    config = uvicorn.Config(
        app=app,
        host="127.0.0.1",
        port=port,
        log_level="info",
        limit_concurrency=10,
        timeout_keep_alive=30,
        access_log=True,
    )

    logger.info(f"Starting Resumable HTTP MCP Server on http://127.0.0.1:{port}/mcp")
    if event_store:
        logger.info("Event store enabled - resumption supported")
    else:
        logger.info("Event store disabled - no resumption support")

    # Start the server
    server = uvicorn.Server(config=config)
    
    try:
        await server.serve()
    except KeyboardInterrupt:
        logger.info("Server stopped by user")
    except Exception as e:
        logger.error(f"Server error: {e}")
        raise


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(description="Resumable HTTP MCP Server")
    parser.add_argument("--port", type=int, default=8006, help="Port to listen on (default: 8006)")
    parser.add_argument("--no-event-store", action="store_true", help="Disable event store (no resumption)")
    
    args = parser.parse_args()
    
    # Configure logging
    logging.basicConfig(level=logging.INFO)
    
    # Run the server
    asyncio.run(run_server(
        port=args.port,
        with_event_store=not args.no_event_store
    ))


if __name__ == "__main__":
    main()
