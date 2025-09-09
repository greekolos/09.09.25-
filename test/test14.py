# запрос по поиску по статусу
import requests
import random

BASE_URL = "https://petstore.swagger.io/v2/pet/findByStatus"
STATUS = "available"  # 👈 здесь меняешь статус на available / pending / sold

def test_get_pets_by_status():
    # 1. Делаем GET-запрос
    response = requests.get(BASE_URL, params={"status": STATUS})
    assert response.status_code == 200, f"Ошибка: {response.status_code} {response.text}"

    # 2. Проверяем, что вернулся список
    pets = response.json()
    assert isinstance(pets, list), f"Ожидался список, а пришло: {pets}"

    # 3. Проверяем, что у всех питомцев статус правильный
    assert all(pet.get("status") == STATUS for pet in pets), "Есть питомцы с другим статусом"

    # 4. Для наглядности выводим результат
    print(f"\n✅ Найдено {len(pets)} питомцев со статусом '{STATUS}'")
    if pets:
        print(f"Пример питомца: {random.choice(pets)}")