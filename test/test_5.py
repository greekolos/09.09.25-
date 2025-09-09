#API-5 - Добавление игры в "список желаемого" юзера
#Написать автотест для проверки функциональности,
#которая позволяет юзерам добавлять игры в свой список желаемого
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
def test_user_can_add_game_to_wishlist(base_url):
    # 1. Сброс тестовой среды
    r = requests.post(f"{base_url}/setup", headers=HEADERS)
    assert r.status_code in (200, 205), f"Setup error: {r.text}"

    # 2. Получаем список пользователей
    r = requests.get(f"{base_url}/users", headers=HEADERS)
    assert r.status_code == 200, f"Failed to fetch users: {r.text}"
    users = r.json().get("users", [])
    assert users, "Список пользователей пуст"

    # 3. Выбираем пользователя
    user = random.choice(users)
    user_uuid = user["uuid"]
    print(f"\nSelected user for wishlist: {user}")

    # 4. Получаем список игр
    r = requests.get(f"{base_url}/games", headers=HEADERS)
    assert r.status_code == 200, f"Failed to fetch games: {r.text}"
    games = r.json().get("games", [])
    assert games, "Список игр пуст"

    # 5. Выбираем игру
    game = random.choice(games)
    game_uuid = game["uuid"]
    print(f"Selected game to add: {game}")

    # 6. Добавляем игру в список желаемого
    payload = {"item_uuid": game_uuid}
    r = requests.post(f"{base_url}/users/{user_uuid}/wishlist/add", headers=HEADERS, json=payload)
    print(f"Response after adding game: {r.status_code} {r.text}")
    assert r.status_code == 200, f"Failed to add game to wishlist: {r.text}"

    # 7. Проверяем, что игра добавилась в список желаемого
    r = requests.get(f"{base_url}/users/{user_uuid}/wishlist/", headers=HEADERS)
    assert r.status_code == 200, f"Failed to fetch wishlist: {r.text}"
    wishlist = r.json().get("items", [])  # <-- изменено с "games" на "items"
    print(f"Wishlist after addition: {wishlist}")
    assert any(g["uuid"] == game_uuid for g in wishlist), "Game not found in wishlist"
