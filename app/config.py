
from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

    # AWS Configuration
    AWS_REGION: str = "us-east-1"
    AWS_ACCESS_KEY_ID: str = ""
    AWS_SECRET_ACCESS_KEY: str = ""

    # Amazon Bedrock Models
    BEDROCK_EMBED_MODEL: str = "amazon.titan-embed-text-v2:0"
    BEDROCK_CHAT_MODEL: str = "apac.amazon.nova-lite-v1:0"

    # S3 Configuration
    s3_BUCKET: str = ""

    # Database Configuration
    database_url: str = ""

    # Embedding Configuration
    embed_dimensions: int = 1024

    # File Upload Configuration
    max_upload_bytes: int = 10485760

    # Pinecone Configuration
    pinecone_api_key: str = ""
    pinecone_index_name: str = "hind-enterprise-ai-index"
    pinecone_cloud: str = "aws"
    pinecone_region: str = "us-east-1"
    pinecone_ready_timeout: int = 180

    # Retrieval Configuration
    min_relevance: float = 0.25

    # Human-in-the-Loop Configuration
    hitl_enabled: bool = True

    # Conversation Memory
    memory_turns: int = 6


@lru_cache()
def get_settings() -> Settings:
    return Settings()
