from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

app = FastAPI(
    title="Infrastructure Management API",
    version="1.0.0"
)

class Server(BaseModel):
    id: int
    name: str
    environment: str
    status: str


servers = [
    Server(id=1, name="web-prod-01", environment="production", status="running"),
    Server(id=2, name="web-prod-02", environment="production", status="stopped"),
    Server(id=3, name="app-dev-01", environment="development", status="running"),
    Server(id=4, name="db-prod-01", environment="production", status="running"),
    Server(id=5, name="app-test-01", environment="testing", status="running"),
]


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/servers")
def list_servers(environment: Optional[str] = None):
    if environment:
        return [
            server for server in servers
            if server.environment == environment
        ]

    return servers


@app.get("/servers/{server_id}")
def get_server(server_id: int):
    for server in servers:
        if server.id == server_id:
            return server

    raise HTTPException(status_code=404, detail="Server not found")


@app.post("/servers/{server_id}/restart")
def restart_server(server_id: int):
    for server in servers:
        if server.id == server_id:
            server.status = "running"

            return {
                "message": f"Server {server.name} restarted successfully",
                "server": server
            }

    raise HTTPException(status_code=404, detail="Server not found")
