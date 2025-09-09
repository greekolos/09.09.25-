import requests

BASE_URL = "https://petstore.swagger.io/v2/pet"

def test_create_and_delete_pet_auto_id():
    # 1. Создаём питомца (ID создаётся автоматически)
    payload = {
        "name": "doggie",
        "photoUrls": ["string"],
        "tags": [{"id": 0, "name": "string"}],
        "status": "available"
    }
    response = requests.post(BASE_URL, json=payload)
    assert response.status_code == 200, f"Ошибка создания питомца: {response.status_code} {response.text}"

    pet_data = response.json()
    pet_id = pet_data["id"]
    print(f"Питомец создан с ID: {pet_id}")