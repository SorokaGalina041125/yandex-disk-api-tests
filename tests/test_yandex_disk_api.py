import pytest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from yandex_disk_api import YandexDiskAPI


@pytest.fixture
def api():
    return YandexDiskAPI()


@pytest.fixture
def unique_folder():
    import time
    return f"test_folder_{int(time.time())}"


class TestYandexDiskAPI:
    
    def test_create_folder_success(self, api, unique_folder):
        """Позитивный тест: создание папки"""
        response = api.create_folder(unique_folder)
        assert response.status_code == 201
        assert api.folder_exists(unique_folder) is True
        # Очистка
        api.delete_folder(unique_folder)
    
    def test_create_existing_folder(self, api):
        """Негативный тест: создание существующей папки"""
        folder = "existing_test_folder"
        
        # Создаём первый раз
        response1 = api.create_folder(folder)
        assert response1.status_code == 201
        
        # Создаём второй раз
        response2 = api.create_folder(folder)
        assert response2.status_code == 409
        
        # Очистка
        api.delete_folder(folder)
    
    def test_create_folder_invalid_token(self):
        """Негативный тест: неверный токен"""
        invalid_api = YandexDiskAPI(token="invalid_token")
        response = invalid_api.create_folder("test")
        assert response.status_code == 401
    
    def test_create_folder_empty_name(self, api):
        """Негативный тест: пустое имя папки"""
        response = api.create_folder("")
        assert response.status_code == 400
    
    def test_folder_exists_method(self, api, unique_folder):
        """Тест метода folder_exists"""
        assert api.folder_exists(unique_folder) is False
        
        api.create_folder(unique_folder)
        assert api.folder_exists(unique_folder) is True
        
        api.delete_folder(unique_folder)
        assert api.folder_exists(unique_folder) is False


if __name__ == "__main__":
    pytest.main([__file__, "-v"])