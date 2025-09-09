#API-6 - Получения списка пользователей с использованием пагинации
#Написать автотест проверки функциональности пагинации для эндпоинта /users,
#используя параметры offset и limit для получения списка пользователей.
#Проблема не в тесте, а в dev-версии: offset игнорируется, сервер возвращает одни и те же записи.
import pytest
import requests

BASE_URLS = [
    "https://release-gs.qa-playground.com/api/v1",
    "https://dev-gs.qa-playground.com/api/v1"
]

HEADERS = {
    "Authorization": "Bearer eyJhbGciOiJIUzI1NiIsImtpZCI6IldGZlRBQ0hzYUhvQ3VML1MiLCJ0eXAiOiJKV1QifQ.eyJpc3MiOiJodHRwczovL215a290cWJvY2t6dnphY2NjdWJ6LnN1cGFiYXNlLmNvL2F1dGgvdjEiLCJzdWIiOiIwMDhjN2NlNi01ZjM0LTRmNTktOWZlOC1hNzgzMjQzODY0NGEiLCJhdWQiOiJhdXRoZW50aWNhdGVkIiwiZXhwIjoxNzU3NTk5ODI5LCJpYXQiOjE3NTY5OTk4MjksImVtYWlsIjoibHRlN0B5YW5kZXgucnUiLCJwaG9uZSI6IiIsImFwcF9tZXRhZGF0YSI6eyJwcm92aWRlciI6ImVtYWlsIiwicHJvdmlkZXJzIjpbImVtYWlsIl19LCJ1c2VyX21ldGFkYXRhIjp7ImVtYWlsIjoibHRlN0B5YW5kZXgucnUiLCJlbWFpbF92ZXJpZmllZCI6dHJ1ZSwiZnVsbF9uYW1lIjoi0J_QsNCy0LXQuyIsInBob25lX3ZlcmlmaWVkIjpmYWxzZSwic3ViIjoiMDA4YzdjZTYtNWYzNC00ZjU5LTlmZTgtYTc4MzI0Mzg2NDRhIn0sInJvbGUiOiJhdXRoZW50aWNhdGVkIiwiYWFsIjoiYWFsMSIsImFtciI6W3sibWV0aG9kIjoiZW1haWwvc2lnbnVwIiwidGltZXN0YW1wIjoxNzU2OTk5ODI5fV0sInNlc3Npb25faWQiOiIyOWIwNjBkOC1kMWYzLTQ1NmUtOTU0Ny00ZjA2MDI2NThhOTEiLCJpc19hbm9ueW1vdXMiOmZhbHNlfQ.Gpsd_H72zjT6zGCc1yQyx1CP1y1ZbI7RfzFzfDlxBkI",
    "X-Task-Id": "API-6"
}

@pytest.mark.parametrize("base_url", BASE_URLS)
def test_users_pagination(base_url):
    # 1. Сброс тестовой среды
    r = requests.post(f"{base_url}/setup", headers=HEADERS)
    assert r.status_code in (200, 205), f"Setup error: {r.text}"

    # 2. Получаем полный список пользователей
    r = requests.get(f"{base_url}/users", headers=HEADERS)
    assert r.status_code == 200, f"Failed to fetch users: {r.text}"
    users = r.json().get("users", [])
    total_users = len(users)
    assert total_users > 0, "No users available for pagination test"

    # 3. Тестируем пагинацию с offset и limit
    limit = 3
    offset = 0

    r_page1 = requests.get(f"{base_url}/users?offset={offset}&limit={limit}", headers=HEADERS)
    assert r_page1.status_code == 200
    page1_users = r_page1.json().get("users", [])
    print(f"Page 1 users (offset={offset}, limit={limit}): {[u['uuid'] for u in page1_users]}")
    assert len(page1_users) <= limit

    # 4. Проверяем следующую страницу
    offset = limit
    r_page2 = requests.get(f"{base_url}/users?offset={offset}&limit={limit}", headers=HEADERS)
    assert r_page2.status_code == 200
    page2_users = r_page2.json().get("users", [])
    print(f"Page 2 users (offset={offset}, limit={limit}): {[u['uuid'] for u in page2_users]}")
    assert len(page2_users) <= limit

    # 5. Проверяем, что пользователи на двух страницах не пересекаются
    uuids_page1 = {u["uuid"] for u in page1_users}
    uuids_page2 = {u["uuid"] for u in page2_users}
    assert uuids_page1.isdisjoint(uuids_page2), "Users on page 1 and page 2 should not overlap"
