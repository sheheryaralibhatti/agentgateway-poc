from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

app = FastAPI(
    title="Ticket Management API",
    version="1.0.0"
)


class Ticket(BaseModel):
    id: int
    title: str
    priority: str
    status: str
    assigned_to: str


class CreateTicket(BaseModel):
    title: str
    priority: str
    assigned_to: str


tickets = [
    Ticket(
        id=1,
        title="Production web server unavailable",
        priority="P1",
        status="open",
        assigned_to="infrastructure"
    ),
    Ticket(
        id=2,
        title="Development environment deployment",
        priority="P3",
        status="open",
        assigned_to="development"
    ),
    Ticket(
        id=3,
        title="Database performance degradation",
        priority="P2",
        status="in_progress",
        assigned_to="database"
    ),
]


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/tickets")
def list_tickets(status: Optional[str] = None):
    if status:
        return [
            ticket for ticket in tickets
            if ticket.status == status
        ]

    return tickets


@app.get("/tickets/{ticket_id}")
def get_ticket(ticket_id: int):
    for ticket in tickets:
        if ticket.id == ticket_id:
            return ticket

    raise HTTPException(
        status_code=404,
        detail="Ticket not found"
    )


@app.post("/tickets")
def create_ticket(ticket: CreateTicket):
    new_id = max(
        (existing.id for existing in tickets),
        default=0
    ) + 1

    new_ticket = Ticket(
        id=new_id,
        title=ticket.title,
        priority=ticket.priority,
        status="open",
        assigned_to=ticket.assigned_to
    )

    tickets.append(new_ticket)

    return new_ticket


@app.post("/tickets/{ticket_id}/close")
def close_ticket(ticket_id: int):
    for ticket in tickets:
        if ticket.id == ticket_id:
            ticket.status = "closed"

            return {
                "message": f"Ticket {ticket_id} closed",
                "ticket": ticket
            }

    raise HTTPException(
        status_code=404,
        detail="Ticket not found"
    )