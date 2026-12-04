"""The PydanticAI agent. Each domain's toolset is registered here.

TODO (agent core): usage limits, chat history (history.py), streaming in /chat.
"""

from pydantic_ai import Agent

from app.agent.output import Answer
from app.agent.prompts import system_prompt
from app.config import settings
from app.domains.dining.tools import dining_toolset

agent = Agent(
    settings.llm_model,
    output_type=Answer,
    toolsets=[dining_toolset],
    defer_model_check=True,  # don't require an API key just to import
)


@agent.instructions
def _instructions() -> str:
    return system_prompt()
