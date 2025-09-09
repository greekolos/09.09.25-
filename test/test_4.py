#API-4 - Проверить невозможность обновления юзера уже занятыми данными
#Написать автотест для проверки невозможности обновления юзера уже занятыми данными
#видим, что на 1 окружении тест прохожит отлично, а на 2 окружении, дает изменить логин или мыло на занятый
import pytest
import requests
import random

BASE_URLS = [
    "https://release-gs.qa-playground.com/api/v1",
    "https://dev-gs.qa-playground.com/api/v1"
]

HEADERS = {
    "Authorization": "Bearer eyJhbGciOiJIUzI1NiIsImtpZCI6IldGZlRBQ0hzYUhvQ3VML1MiLCJ0eXAiOiJKV1QifQ.eyJpc3MiOiJodHRwczovL215a290cWJvY2t6dnphY2NjdWJ6LnN1cGFiYXNlLmNvL2F1dGgvdjEiLCJzdWIiOiIwMDhjN2NlNi01ZjM0LTRmNTktOWZlOC1hNzgzMjQzODY0NGEiLCJhdWQiOiJhdXRoZW50aWNhdGVkIiwiZXhwIjoxNzU3NTk5ODI5LCJpYXQiOjE3NTY5OTk4MjksImVtYWlsIjoibHRlN0B5YW5kZXgucnUiLCJwaG9uZSI6IiIsImFwcF9tZXRhZGF0YSI6eyJwcm92aWRlciI6ImVtYWlsIiwicHJvdmlkZXJzIjpbImVtYWlsIl19LCJ1c2VyX21ldGFkYXRhIjp7ImVtYWlsIjoibHRlN0B5YW5kZXgucnUiLCJlbWFpbF92ZXJpZmllZCI6dHJ1ZSwiZnVsbF9uYW1lIjoi0J_QsNCy0LXQuyIsInBob25lX3ZlcmlmaWVkIjpmYWxzZSwic3ViIjoiMDA4YzdjZTYtNWYzNC00ZjU5LTlmZTgtYTc4MzI0Mzg2NDRhIn0sInJvbGUiOiJhdXRoZW50aWNhdGVkIiwiYWFsIjoiYWFsMSIsImFtciI6W3sibWV0aG9kIjoiZW1haWwvc2lnbnVwIiwidGltZXN0YW1wIjoxNzU2OTk5ODI5fV0sInNlc3Npb25faWQiOiIyOWIwNjBkOC1kMWYzLTQ1NmUtOTU0Ny00ZjA2MDI2NThhOTEiLCJpc19hbm9ueW1vdXMiOmZhbHNlfQ.Gpsd_H72zjT6zGCc1yQyx1CP1y1ZbI7RfzFzfDlxBkI",
    "X-Task-Id": "API-4"
}

@pytest.mark.parametrize("base_url", BASE_URLS)
def test_cannot_update_user_with_taken_email_or_nickname(base_url):
    # 1. Сброс тестовой среды
    r = requests.post(f"{base_url}/setup", headers=HEADERS)
    assert r.status_code in (200, 205), f"Setup error: {r.text}"

    # 2. Получаем список пользователей
    r = requests.get(f"{base_url}/users", headers=HEADERS)
    assert r.status_code == 200, f"Failed to fetch users: {r.text}"
    users = r.json().get("users", [])
    assert len(users) >= 2, "Не хватает пользователей для теста"

    # 3. Выбираем первого и второго пользователей
    user1 = random.choice(users)
    user2 = random.choice([u for u in users if u != user1])

    print(f"\nUser 1 (данные для конфликта): {user1}")
    print(f"User 2 (данные для обновления): {user2}")

    # 4. Подготавливаем тело запроса с email и nickname первого пользователя
    payload_email = {"email": user1["email"]}
    payload_nickname = {"nickname": user1["nickname"]}

    # 5. Пытаемся обновить второго пользователя с занятым email
    r_email = requests.patch(f"{base_url}/users/{user2['uuid']}", headers=HEADERS, json=payload_email)
    print(f"Response for email conflict: {r_email.status_code} {r_email.json()}")
    assert r_email.status_code == 409, f"Expected 409, got {r_email.status_code}. Response: {r_email.text}"

    # 6. Пытаемся обновить второго пользователя с занятым nickname
    r_nickname = requests.patch(f"{base_url}/users/{user2['uuid']}", headers=HEADERS, json=payload_nickname)
    print(f"Response for nickname conflict: {r_nickname.status_code} {r_nickname.json()}")
    assert r_nickname.status_code == 409, f"Expected 409, got {r_nickname.status_code}. Response: {r_nickname.text}"

