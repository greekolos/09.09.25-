import requests

BASE_URL = "https://petstore.swagger.io/v2/pet"
PET_ID = 9223372036854775132
def test_create_and_delete_pet_auto_id():


    # 2. Удаляем питомца
    response = requests.delete(f"{BASE_URL}/{PET_ID}")
    assert response.status_code == 200, f"Ошибка удаления: {response.status_code} {response.text}"
    print(f"Питомец {PET_ID} удалён")

    # 3. Проверяем, что питомца больше нет
    response = requests.get(f"{BASE_URL}/{PET_ID}")
    assert response.status_code == 404, f"Питомец {PET_ID} должен отсутствовать, но найден: {response.status_code}"
    print(f"Питомец {PET_ID} не найден (как и ожидалось)")
