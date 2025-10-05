from dotenv import load_dotenv
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = 'Car Price API'
    API_KEY: str = ''
    JWT_SECRET_KEY: str = ''
    JWT_ALGORITHM: str = "HS256"
    REDIS_URL: str = ''
    MODEL_PATH: str = "app/models/model.joblib"
    
    class Config:
        env_file = ".env"
        env_file_encoding = 'utf-8'



settings = Settings() # type: ignore