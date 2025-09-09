# мы не можем знать пароль, т.к нету прав на это и не дает возможность получить эти пароли
# получение данных по емайлу!!
import pytest
import requests

BASE_URLS = [
    "https://release-gs.qa-playground.com/api/v1",
    "https://dev-gs.qa-playground.com/api/v1"
]

HEADERS = {
    "Authorization": "Bearer eyJhbGciOiJIUzI1NiIsImtpZCI6IldGZlRBQ0hzYUhvQ3VML1MiLCJ0eXAiOiJKV1QifQ.eyJpc3MiOiJodHRwczovL215a290cWJvY2t6dnphY2NjdWJ6LnN1cGFiYXNlLmNvL2F1dGgvdjEiLCJzdWIiOiIwMDhjN2NlNi01ZjM0LTRmNTktOWZlOC1hNzgzMjQzODY0NGEiLCJhdWQiOiJhdXRoZW50aWNhdGVkIiwiZXhwIjoxNzU3NTk5ODI5LCJpYXQiOjE3NTY5OTk4MjksImVtYWlsIjoibHRlN0B5YW5kZXgucnUiLCJwaG9uZSI6IiIsImFwcF9tZXRhZGF0YSI6eyJwcm92aWRlciI6ImVtYWlsIiwicHJvdmlkZXJzIjpbImVtYWlsIl19LCJ1c2VyX21ldGFkYXRhIjp7ImVtYWlsIjoibHRlN0B5YW5kZXgucnUiLCJlbWFpbF92ZXJpZmllZCI6dHJ1ZSwiZnVsbF9uYW1lIjoi0J_QsNCy0LXQuyIsInBob25lX3ZlcmlmaWVkIjpmYWxzZSwic3ViIjoiMDA4YzdjZTYtNWYzNC00ZjU5LTlmZTgtYTc4MzI0Mzg2NDRhIn0sInJvbGUiOiJhdXRoZW50aWNhdGVkIiwiYWFsIjoiYWFsMSIsImFtciI6W3sibWV0aG9kIjoiZW1haWwvc2lnbnVwIiwidGltZXN0YW1wIjoxNzU2OTk5ODI5fV0sInNlc3Npb25faWQiOiIyOWIwNjBkOC1kMWYzLTQ1NmUtOTU0Ny00ZjA2MDI2NThhOTEiLCJpc19hbm9ueW1vdXMiOmZhbHNlfQ.Gpsd_H72zjT6zGCc1yQyx1CP1y1ZbI7RfzFzfDlxBkI",
    "X-Task-Id": "API-7"
}

@pytest.mark.parametrize("base_url", BASE_URLS)
def test_get_user_by_email(base_url):
    # 1. Сброс среды
    r = requests.post(f"{base_url}/setup", headers=HEADERS)
    assert r.status_code in (200, 205), f"Setup error: {r.text}"

    # 2. Получаем список пользователей
    r = requests.get(f"{base_url}/users", headers=HEADERS)
    assert r.status_code == 200
    users = r.json().get("users", [])
    assert users, "No users found"

    # 3. Ищем пользователя по email
    target_email = users[0]["email"]  # можно задать конкретный email, если нужен
    user_info = next((u for u in users if u["email"] == target_email), None)
    assert user_info, f"User with email {target_email} not found"

    # 4. Проверяем наличие UUID и других данных
    assert "uuid" in user_info, "UUID missing in user info"
    print(f"User info for {target_email}: {user_info}")

