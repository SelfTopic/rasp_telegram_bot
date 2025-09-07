import requests 
from ..config import config 
from typing import Optional

class ApiService:

    url = config.API_URL
    secret_key = config.SECRET_API_KEY
    schedule_url = "schedule/{day}/{group}"
    group_url = "schedule/{group}"

    def __init__(self) -> None:
        pass 

    def get_today_image(self, group: str) -> bytes | None:

        res = requests.get(
            url=f"{self.url}/{self.schedule_url.format(day="today", group=group)}",
            headers={ "Token-Self": self.secret_key }  
        )

        result: Optional[bytes] = res.content

        return result
    
    def get_tomorrow_image(self, group: str) -> bytes | None:

        res = requests.get(
            url=f"{self.url}/{self.schedule_url.format(day="tommorow", group=group)}",
            headers={ "Token-Self": self.secret_key }  
        )

        result: Optional[bytes] = res.content

        return result
    
    def is_valid_group(self, group: str) -> bool:

        res = requests.get(
            url=f"{self.url}/{self.group_url.format(group=group)}"    
        )

        result = res.json()

        return result is not None