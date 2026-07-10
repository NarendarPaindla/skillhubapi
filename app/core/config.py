from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    project_name:str
    project_version:str
    debug:bool
    api_v1:str
    mongodb_url:str
    database_name:str
    class Config:
        env_file=".env"
settings=Settings()