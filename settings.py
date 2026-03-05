from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Reads from env vars first, then falls back to .env file — no manual os.getenv needed
    openai_api_key: str = ""
    anthropic_api_key: str = ""

    model_config = SettingsConfigDict(env_file=".env")


# Singleton — import this anywhere in the project
settings = Settings()


if __name__ == "__main__":
    s = Settings()
    print(f"OpenAI key set:    {bool(s.openai_api_key)}")
    print(f"Anthropic key set: {bool(s.anthropic_api_key)}")
