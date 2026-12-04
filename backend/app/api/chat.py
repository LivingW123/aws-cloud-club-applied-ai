"""POST /chat. Routes stay thin: they call the agent and return its answer.

TODO (agent core): replace the stub with the PydanticAI agent and streaming.
"""

from datetime import datetime

from fastapi import APIRouter
from pydantic import BaseModel

from app.agent.output import Answer
from app.common.sources import Source
from app.config import settings

router = APIRouter()


class ChatRequest(BaseModel):
    message: str
    conversation_id: str | None = None


@router.post("/chat", response_model=Answer)
async def chat(request: ChatRequest) -> Answer:
    # Stub answer so the app can be built before the agent is ready.
    return Answer(
        answer=f"(stub) You asked: {request.message}",
        sources=[
            Source(
                source_url="https://dining.rice.edu/",
                fetched_at=datetime.now(settings.tz),
            )
        ],
    )
