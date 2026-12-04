"""App settings, loaded from environment variables or backend/.env."""

from zoneinfo import ZoneInfo

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    # PydanticAI model string, e.g. "anthropic:claude-haiku-5-5", "openai:gpt-5-mini", "deepseek:deepseek-chat"
    llm_model: str = "anthropic:claude-haiku-5-5"
    database_url: str = "postgresql+asyncpg://askrice:askrice@localhost:5432/askrice"
    timezone: str = "America/Chicago"  # Houston

    @property
    def tz(self) -> ZoneInfo:
        return ZoneInfo(self.timezone)


settings = Settings()
