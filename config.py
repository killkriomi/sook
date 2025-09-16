
from pydantic_settings import BaseSettings, SettingsConfigDict

#BOT_TOKEN = os.getenv("BOT_TOKEN")

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        case_sensitive=False
    )
    BOT_TOKEN: str

# BOT_TOKEN = "7768160188:AAFNeLlCZYp0obt-74bDLc8lpZWTJH8SLHE"

Settings = Settings()