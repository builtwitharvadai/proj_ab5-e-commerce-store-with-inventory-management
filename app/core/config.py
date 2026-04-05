"""Application configuration management using Pydantic Settings."""

from typing import List, Literal
from pydantic import Field, field_validator, PostgresDsn, RedisDsn
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # Application Configuration
    app_name: str = Field(default="E-Commerce Platform", description="Application name")
    environment: Literal["dev", "staging", "prod"] = Field(
        default="dev", description="Application environment"
    )
    debug: bool = Field(default=False, description="Debug mode")
    api_prefix: str = Field(default="/api/v1", description="API route prefix")

    # Server Configuration
    host: str = Field(default="0.0.0.0", description="Server host")
    port: int = Field(default=8000, ge=1, le=65535, description="Server port")

    # Database Configuration
    database_url: PostgresDsn = Field(
        default="postgresql://postgres:postgres@localhost:5432/ecommerce_db",
        description="PostgreSQL database URL",
    )
    db_echo: bool = Field(default=False, description="SQLAlchemy echo SQL statements")

    # Redis Configuration
    redis_url: RedisDsn = Field(
        default="redis://localhost:6379/0", description="Redis connection URL"
    )
    redis_cache_ttl: int = Field(
        default=3600, ge=0, description="Default Redis cache TTL in seconds"
    )

    # Security Configuration
    secret_key: str = Field(
        default="change-this-secret-key-in-production",
        min_length=32,
        description="Application secret key for signing",
    )
    jwt_secret_key: str = Field(
        default="change-this-jwt-secret-key-in-production",
        min_length=32,
        description="JWT token signing key",
    )
    jwt_algorithm: str = Field(default="HS256", description="JWT signing algorithm")
    access_token_expire_minutes: int = Field(
        default=30, ge=1, description="Access token expiration time in minutes"
    )
    refresh_token_expire_days: int = Field(
        default=7, ge=1, description="Refresh token expiration time in days"
    )

    # CORS Configuration
    cors_origins: List[str] = Field(
        default=["http://localhost:3000", "http://localhost:8000"],
        description="Allowed CORS origins",
    )
    cors_allow_credentials: bool = Field(
        default=True, description="Allow CORS credentials"
    )
    cors_allow_methods: List[str] = Field(
        default=["*"], description="Allowed CORS methods"
    )
    cors_allow_headers: List[str] = Field(
        default=["*"], description="Allowed CORS headers"
    )

    # Pagination Configuration
    default_page_size: int = Field(
        default=20, ge=1, le=100, description="Default pagination page size"
    )
    max_page_size: int = Field(
        default=100, ge=1, le=1000, description="Maximum pagination page size"
    )

    # File Upload Configuration
    max_upload_size: int = Field(
        default=5242880, ge=0, description="Maximum file upload size in bytes (5MB)"
    )
    allowed_upload_extensions: List[str] = Field(
        default=[".jpg", ".jpeg", ".png", ".gif", ".pdf"],
        description="Allowed file upload extensions",
    )

    # Email Configuration (Optional)
    smtp_host: str = Field(default="", description="SMTP server host")
    smtp_port: int = Field(default=587, ge=1, le=65535, description="SMTP server port")
    smtp_user: str = Field(default="", description="SMTP username")
    smtp_password: str = Field(default="", description="SMTP password")
    email_from: str = Field(
        default="noreply@example.com", description="Default email sender address"
    )

    # Logging Configuration
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = Field(
        default="INFO", description="Logging level"
    )
    log_format: Literal["json", "text"] = Field(
        default="json", description="Log output format"
    )

    @field_validator("cors_origins", mode="before")
    @classmethod
    def parse_cors_origins(cls, v: str | List[str]) -> List[str]:
        """Parse CORS origins from comma-separated string or list."""
        if isinstance(v, str):
            return [origin.strip() for origin in v.split(",") if origin.strip()]
        return v

    @field_validator("cors_allow_methods", mode="before")
    @classmethod
    def parse_cors_methods(cls, v: str | List[str]) -> List[str]:
        """Parse CORS methods from comma-separated string or list."""
        if isinstance(v, str):
            return [method.strip() for method in v.split(",") if method.strip()]
        return v

    @field_validator("cors_allow_headers", mode="before")
    @classmethod
    def parse_cors_headers(cls, v: str | List[str]) -> List[str]:
        """Parse CORS headers from comma-separated string or list."""
        if isinstance(v, str):
            return [header.strip() for header in v.split(",") if header.strip()]
        return v

    @field_validator("allowed_upload_extensions", mode="before")
    @classmethod
    def parse_upload_extensions(cls, v: str | List[str]) -> List[str]:
        """Parse allowed upload extensions from comma-separated string or list."""
        if isinstance(v, str):
            extensions = [ext.strip() for ext in v.split(",") if ext.strip()]
            # Ensure extensions start with a dot
            return [ext if ext.startswith(".") else f".{ext}" for ext in extensions]
        return v

    @property
    def is_development(self) -> bool:
        """Check if running in development environment."""
        return self.environment == "dev"

    @property
    def is_production(self) -> bool:
        """Check if running in production environment."""
        return self.environment == "prod"

    @property
    def database_url_str(self) -> str:
        """Get database URL as string."""
        return str(self.database_url)

    @property
    def redis_url_str(self) -> str:
        """Get Redis URL as string."""
        return str(self.redis_url)


# Global settings instance
settings = Settings()
