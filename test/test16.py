# создать питомца, удалить по id и проверить это!!!!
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

    # 2. Удаляем питомца
    response = requests.delete(f"{BASE_URL}/{pet_id}")
    assert response.status_code == 200, f"Ошибка удаления: {response.status_code} {response.text}"
    print(f"Питомец {pet_id} удалён")

    # 3. Проверяем, что питомца больше нет
    response = requests.get(f"{BASE_URL}/{pet_id}")
    assert response.status_code == 404, f"Питомец {pet_id} должен отсутствовать, но найден: {response.status_code}"
    print(f"Питомец {pet_id} не найден (как и ожидалось)")



