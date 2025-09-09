# создание множества питомцев
import pytest
import requests

BASE_URL = "https://petstore.swagger.io/v2/pet"

@pytest.mark.parametrize("pet_name", ["doggie", "kitty", "parrot"])
def test_create_pet(pet_name):
    # 1. Подготовка тела запроса
    payload = {
        "id": 0,  # сервер сам назначит уникальный id
        "category": {
            "id": 0,
            "name": "string"
        },
        "name": pet_name,
        "photoUrls": ["string"],
        "tags": [
            {
                "id": 0,
                "name": "string"
            }
        ],
        "status": "available"
    }

    headers = {
        "accept": "application/json",
        "Content-Type": "application/json"
    }

    # 2. Отправляем запрос
    response = requests.post(BASE_URL, json=payload, headers=headers)

    # 3. Проверки
    assert response.status_code == 200, f"Unexpected status: {response.status_code}, body: {response.text}"
    data = response.json()

    # 4. Проверка, что имя совпадает
    assert data["name"] == pet_name, f"Expected name {pet_name}, got {data['name']}"
    assert data["status"] == "available"

    print(f"\n✅ Pet created: {data}")