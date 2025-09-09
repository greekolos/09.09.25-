# поиск по id
import requests

BASE_URL = "https://petstore.swagger.io/v2/pet"
PET_ID = 9223372036854775807  # 👈 id питомца

def test_get_pet_by_id():
    # 1. Отправляем GET /pet/{petId}
    response = requests.get(f"{BASE_URL}/{PET_ID}")
    assert response.status_code == 200, f"Ошибка: {response.status_code} {response.text}"

    pet = response.json()

    # 2. Проверяем, что id совпадает
    assert pet.get("id") == PET_ID, f"Ожидался id {PET_ID}, но пришло {pet.get('id')}"

    # 3. Выводим информацию
    print(f"\n✅ Найден питомец с id={PET_ID}:")
    print(pet)