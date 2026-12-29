import os
import httpx

from fastmcp import FastMCP

mcp = FastMCP("Infrastructure MCP Server")

API_URL = os.getenv(
    "INFRASTRUCTURE_API_URL",
    "http://infrastructure-api:8000"
)


@mcp.tool()
async def list_servers() -> list:
    """List all infrastructure servers and their current status."""

    async with httpx.AsyncClient(timeout=10) as client:
        response = await client.get(f"{API_URL}/servers")
        response.raise_for_status()
        return response.json()


@mcp.tool()
async def get_server_details(server_id: int) -> dict:
    """Retrieve detailed information about a server using its ID."""

    async with httpx.AsyncClient(timeout=10) as client:
        response = await client.get(
            f"{API_URL}/servers/{server_id}"
        )
        response.raise_for_status()
        return response.json()


@mcp.tool()
async def get_servers_by_environment(environment: str) -> list:
    """List servers belonging to a specific environment.

    Valid environments: production, development, testing.
    """

    async with httpx.AsyncClient(timeout=10) as client:
        response = await client.get(
            f"{API_URL}/servers",
            params={"environment": environment}
        )
        response.raise_for_status()
        return response.json()


@mcp.tool()
async def restart_server(server_id: int) -> dict:
    """Simulate restarting a server using its ID.

    This tool changes the server status to running.
    It does not restart real infrastructure.
    """

    async with httpx.AsyncClient(timeout=10) as client:
        response = await client.post(
            f"{API_URL}/servers/{server_id}/restart"
        )
        response.raise_for_status()
        return response.json()


if __name__ == "__main__":
    mcp.run(
        transport="http",
        host="0.0.0.0",
        port=8001
    )