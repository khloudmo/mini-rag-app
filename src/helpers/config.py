from typing import List
from pydantic_settings import BaseSettings

class Settings(BaseSettings):

    APP_NAME: str
    APP_VERSION: str
    
    FILE_ALLOWED_TYPES: List[str]
    MAX_FILE_SIZE_MB: int
    FILE_DEFAULT_CHUNK_SIZE: int

    MONGODB_URI: str
    MONGODB_DATABASE: str
    
    VECTORDB_BACKEND: str
    QDRANT_DB_PATH: str
    QDRANT_DISTANCE_METHOD: str
    
    GENERATION_BACKEND: str
    EMBEDDING_BACKEND: str

    OPENAI_API_KEY: str = None
    OPENAI_API_URL: str = None
    
    COHERE_API_KEY: str = None
    
    OLLAMA_HOST: str = "http://localhost:11434"

    GENERATION_MODEL_ID: str = None 
    EMBEDDING_MODEL_ID: str = None
    EMBEDDING_MODEL_SIZE: int = None
    INPUT_DEFAULT_MAX_CHARACTERS: int = None
    GENERATION_DEFAULT_MAX_OUTPUT_TOKENS: int = None
    GENERATION_DEFAULT_TEMPERATURE: float = None

    class Config:
        env_file = ".env"


def get_settings():
    return Settings()
