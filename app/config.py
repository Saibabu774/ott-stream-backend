from pydantic_settings import BaseSettings
from pathlib import Path


class Settings(BaseSettings):

    # Application
    APP_NAME: str = "OTT Streaming Platform"
    VERSION: str = "1.0.0"

    # Database
    DATABASE_URL: str = "mysql+pymysql://root:password@localhost/ott_platform"

    # JWT Security
    SECRET_KEY: str = "your_secret_key_change_this"
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    # API Key Security
    API_KEY_SECRET: str = "api_key_secret_change_this"

    # Upload Settings
    UPLOAD_FOLDER: str = "app/uploads"
    VIDEO_FOLDER: str = "app/uploads/videos"
    MUSIC_FOLDER: str = "app/uploads/music"

    # Streaming
    STREAM_CHUNK_SIZE: int = 1024 * 1024

    # Environment
    DEBUG: bool = True


    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()


# Create upload directories
Path(settings.UPLOAD_FOLDER).mkdir(
    parents=True,
    exist_ok=True
)

Path(settings.VIDEO_FOLDER).mkdir(
    parents=True,
    exist_ok=True
)

Path(settings.MUSIC_FOLDER).mkdir(
    parents=True,
    exist_ok=True
)