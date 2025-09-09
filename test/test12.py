# добавить питомца
import requests
import pytest

BASE_URL = "https://petstore.swagger.io/v2/pet"

def test_create_one_pet():
    # 1. Подготовка тела запроса
    payload = {
        "id": 0,  # сервер сам назначит уникальный id
        "category": {
            "id": 1,
            "name": "dogs"
        },
        "name": "dolly",
        "photoUrls": ["string"],
        "tags": [
            {
                "id": 1,
                "name": "cute"
            }
        ],
        "status": "available"
    }

    # 2. Отправляем POST /pet
    response = requests.post(BASE_URL, json=payload)

    # 3. Проверка создания
    assert response.status_code == 200, f"Unexpected status: {response.status_code}, body: {response.text}"
    data = response.json()
    assert data["name"] == "dolly"
    assert data["status"] == "available"

    print(f"\n✅ Pet created: {data}")
