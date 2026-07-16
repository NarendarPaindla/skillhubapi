from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    project_name:str
    project_version:str
    debug:bool
    api_prefix:str
    mongodb_url:str
    database_name:str
    secret_key:str
    algorithm:str
    access_token_expire_minutes:int
    
    class Config:
        env_file=".env"
settings=Settings()