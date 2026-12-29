import os
import httpx

from fastmcp import FastMCP

mcp = FastMCP("Ticket Management MCP Server")

API_URL = os.getenv(
    "TICKET_API_URL",
    "http://ticket-api:8002"
)


@mcp.tool()
async def list_tickets() -> list:
    """List all tickets."""

    async with httpx.AsyncClient(timeout=10) as client:
        response = await client.get(
            f"{API_URL}/tickets"
        )
        response.raise_for_status()
        return response.json()


@mcp.tool()
async def get_ticket_details(ticket_id: int) -> dict:
    """Retrieve details of a ticket by ID."""

    async with httpx.AsyncClient(timeout=10) as client:
        response = await client.get(
            f"{API_URL}/tickets/{ticket_id}"
        )
        response.raise_for_status()
        return response.json()


@mcp.tool()
async def get_tickets_by_status(status: str) -> list:
    """List tickets filtered by status.

    Valid statuses: open, in_progress, closed.
    """

    async with httpx.AsyncClient(timeout=10) as client:
        response = await client.get(
            f"{API_URL}/tickets",
            params={"status": status}
        )
        response.raise_for_status()
        return response.json()


@mcp.tool()
async def create_ticket(
    title: str,
    priority: str,
    assigned_to: str
) -> dict:
    """Create a new ticket.

    Valid priorities: P1, P2, P3.
    """

    async with httpx.AsyncClient(timeout=10) as client:
        response = await client.post(
            f"{API_URL}/tickets",
            json={
                "title": title,
                "priority": priority,
                "assigned_to": assigned_to
            }
        )
        response.raise_for_status()
        return response.json()


@mcp.tool()
async def close_ticket(ticket_id: int) -> dict:
    """Close an existing ticket by ID."""

    async with httpx.AsyncClient(timeout=10) as client:
        response = await client.post(
            f"{API_URL}/tickets/{ticket_id}/close"
        )
        response.raise_for_status()
        return response.json()


if __name__ == "__main__":
    mcp.run(
        transport="http",
        host="0.0.0.0",
        port=8003
    )