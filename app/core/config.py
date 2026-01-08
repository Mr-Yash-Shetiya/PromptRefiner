from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "PromptRefine"
    OLLAMA_URL: str = "http://localhost:11434"
    DATABASE_URL: str = "sqlite+aiosqlite:///./sql_app.db"
    SECRET_KEY: str = "your-secret-key-for-jwt"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    class Config:
        env_file = ".env"

settings = Settings()

'''
    pydantic_settings is a module in Pydantic (Pydantic v2+) designed for handling configuration settings.

    Key points:
        1. It allows you to define app settings as Python classes.
        2. Can read values from environment variables or .env files automatically.
        3. Provides type validation (so if you say a variable is int, it will convert/check it).
'''

'''
    BaseSettings is a special class in pydantic_settings that Settings class inherits from.
    Pydantic automatically:
        1. Looks for environment variables (os.environ).
        2. Looks in .env file if defined.
        3. Uses defaults in the class if nothing is found.
'''

'''
    Centralized config in one class (Settings).
    Automatic type validation.
    Easy to override per environment (.env or actual OS env vars).
    Safer for production secrets.

    Don't need to redefine these variables in every file.
    Just import settings which is instance of class Settings from config.py
'''