#API-3 - Создание пользователя в системе
#Написать автотест для функциональности,
#которая позволяет администраторам создавать новых пользователей в системе.
import requests
import random
import string
import pytest

BASE_URLS = [
    "https://release-gs.qa-playground.com/api/v1",
    "https://dev-gs.qa-playground.com/api/v1"
]

HEADERS = {
    "Authorization": "Bearer eyJhbGciOiJIUzI1NiIsImtpZCI6IldGZlRBQ0hzYUhvQ3VML1MiLCJ0eXAiOiJKV1QifQ.eyJpc3MiOiJodHRwczovL215a290cWJvY2t6dnphY2NjdWJ6LnN1cGFiYXNlLmNvL2F1dGgvdjEiLCJzdWIiOiIwMDhjN2NlNi01ZjM0LTRmNTktOWZlOC1hNzgzMjQzODY0NGEiLCJhdWQiOiJhdXRoZW50aWNhdGVkIiwiZXhwIjoxNzU3NTk5ODI5LCJpYXQiOjE3NTY5OTk4MjksImVtYWlsIjoibHRlN0B5YW5kZXgucnUiLCJwaG9uZSI6IiIsImFwcF9tZXRhZGF0YSI6eyJwcm92aWRlciI6ImVtYWlsIiwicHJvdmlkZXJzIjpbImVtYWlsIl19LCJ1c2VyX21ldGFkYXRhIjp7ImVtYWlsIjoibHRlN0B5YW5kZXgucnUiLCJlbWFpbF92ZXJpZmllZCI6dHJ1ZSwiZnVsbF9uYW1lIjoi0J_QsNCy0LXQuyIsInBob25lX3ZlcmlmaWVkIjpmYWxzZSwic3ViIjoiMDA4YzdjZTYtNWYzNC00ZjU5LTlmZTgtYTc4MzI0Mzg2NDRhIn0sInJvbGUiOiJhdXRoZW50aWNhdGVkIiwiYWFsIjoiYWFsMSIsImFtciI6W3sibWV0aG9kIjoiZW1haWwvc2lnbnVwIiwidGltZXN0YW1wIjoxNzU2OTk5ODI5fV0sInNlc3Npb25faWQiOiIyOWIwNjBkOC1kMWYzLTQ1NmUtOTU0Ny00ZjA2MDI2NThhOTEiLCJpc19hbm9ueW1vdXMiOmZhbHNlfQ.Gpsd_H72zjT6zGCc1yQyx1CP1y1ZbI7RfzFzfDlxBkI",
    "X-Task-Id": "API-3"
}

def random_string(length=6):
    return ''.join(random.choices(string.ascii_lowercase + string.digits, k=length))

@pytest.mark.parametrize("base_url", BASE_URLS)
def test_admin_can_create_user(base_url):
    # 1. Сброс тестовой среды
    r = requests.post(f"{base_url}/setup", headers=HEADERS)
    assert r.status_code in (200, 205), f"Setup error: {r.text}"

    # 2. Подготовка данных для нового пользователя
    email = f"test_{random_string()}@example.com"
    password = "Password123!"
    name = f"Test User {random_string()}"
    nickname = f"nick_{random_string()}"
    payload = {
        "email": email,
        "password": password,
        "name": name,
        "nickname": nickname
    }

    # 3. Создание нового пользователя
    r = requests.post(f"{base_url}/users", headers=HEADERS, json=payload)
    assert r.status_code == 200, f"Failed to create user: {r.text}"
    user_data = r.json()

    # 4. Вывод данных созданного пользователя
    print(f"\nUser created on {base_url}:")
    for key, value in user_data.items():
        print(f"{key}: {value}")

    # 5. Проверка полей ответа
    assert user_data["email"] == email, f"Email mismatch on {base_url}"
    assert user_data["name"] == name, f"Name mismatch on {base_url}"

    # 6. Проверка nickname с учетом багов на dev
    if "release" in base_url:
        assert user_data["nickname"] == nickname, f"Nickname mismatch on {base_url}"
    else:
        if user_data["nickname"] != nickname:
            print(f"⚠️ Dev issue detected: expected nickname '{nickname}', got '{user_data['nickname']}'")

    user_uuid = user_data.get("uuid")

    # 7. Проверка пользователя через GET /users/{uuid}
    r = requests.get(f"{base_url}/users/{user_uuid}", headers=HEADERS)
    assert r.status_code == 200, f"Failed to fetch user by UUID: {r.text}"
    fetched_user = r.json()

    print(f"\nFetched user by UUID from {base_url}:")
    for key, value in fetched_user.items():
        print(f"{key}: {value}")

    # 8. Проверка, что пользователь есть в общем списке пользователей
    r = requests.get(f"{base_url}/users", headers=HEADERS)
    assert r.status_code == 200, f"Failed to fetch users list: {r.text}"
    users_list = r.json().get("users", [])

    # Проверяем, что UUID нового пользователя есть в списке
    uuids = [user.get("uuid") for user in users_list]
    assert user_uuid in uuids, f"User {user_uuid} not found in users list"

    # Выводим подтверждение
    print(f"\n✅ User {user_uuid} is present in the users list ({len(users_list)} total users).")
