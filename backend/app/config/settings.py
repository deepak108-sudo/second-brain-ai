from pydantic import Field
from pydantic_settings import (
    BaseSettings,
    SettingsConfigDict,
)


class Settings(BaseSettings):
    """
    Application configuration loaded from environment variables.
    """

    # -----------------------------
    # Qdrant Configuration
    # -----------------------------
    qdrant_host: str

    qdrant_port: int

    qdrant_collection: str

    # -----------------------------
    # Embedding Configuration
    # -----------------------------
    embedding_dimension: int

    # -----------------------------
    # Search Configuration
    # -----------------------------
    search_top_k: int = Field(
        default=5,
        ge=1,
        le=20,
        description="Default number of search results.",
    )

    search_score_threshold: float = Field(
        default=0.75,
        ge=0.0,
        le=1.0,
        description="Minimum similarity score required to keep a search result.",
    )

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
    )


settings = Settings()