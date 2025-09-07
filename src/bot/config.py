from dotenv import load_dotenv 
from typing import Optional
import os 

load_dotenv()

class Config:

    BOT_TOKEN: str = os.environ.get("BOT_TOKEN", default="None")
    SECRET_API_KEY: str = os.environ.get("SECRET_API_KEY", default="None")
    API_URL: str = os.environ.get("API_URL", default="None")
    DATABASE_URL: str = os.environ.get("DATABASE_URL", default="None")
    
    def __init__(self) -> None:
        if self.BOT_TOKEN == "None":
            raise ValueError("Bot toklen not found in env file")
        
        if self.SECRET_API_KEY == "None":
            raise ValueError("Secret api key not found in env file")
        
        if self.API_URL == "None":
            raise ValueError("Api url not found in env file")
        
        if self.DATABASE_URL == "None":
            raise ValueError("Database url not found in database")
    
config = Config()

__all__ = ["config"]