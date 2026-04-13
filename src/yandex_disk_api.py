import requests
import os
from dotenv import load_dotenv

load_dotenv()

class YandexDiskAPI:
    BASE_URL = "https://cloud-api.yandex.net/v1/disk"
    
    def __init__(self, token=None):
        self.token = token or os.getenv("YANDEX_DISK_TOKEN")
        if not self.token:
            raise ValueError("Токен не найден. Создайте .env файл с YANDEX_DISK_TOKEN")
        
        self.headers = {
            "Authorization": f"OAuth {self.token}",
            "Content-Type": "application/json"
        }
    
    def create_folder(self, folder_path):
        url = f"{self.BASE_URL}/resources"
        params = {"path": folder_path}
        return requests.put(url, headers=self.headers, params=params)
    
    def get_folder_info(self, folder_path):
        url = f"{self.BASE_URL}/resources"
        params = {"path": folder_path}
        response = requests.get(url, headers=self.headers, params=params)
        return response.json() if response.status_code == 200 else None
    
    def delete_folder(self, folder_path, permanently=True):
        url = f"{self.BASE_URL}/resources"
        params = {"path": folder_path, "permanently": permanently}
        return requests.delete(url, headers=self.headers, params=params)
    
    def folder_exists(self, folder_path):
        return self.get_folder_info(folder_path) is not None