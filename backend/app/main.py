"""FastAPI app. Run with: uv run uvicorn app.main:app --reload"""

from fastapi import FastAPI

from app.api import chat

app = FastAPI(title="Ask Rice")
app.include_router(chat.router)


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}
