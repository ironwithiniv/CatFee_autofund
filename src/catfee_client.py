import requests
from src.config import settings


BASE_URL = "https://api.catfee.io/v1"


def get_account_info():
    headers = {"X-API-KEY": settings.catfee_api_key}
    response = requests.get(f"{BASE_URL}/account", headers=headers)
    response.raise_for_status()
    return response.json()

