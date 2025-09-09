#API-10 - Получение списка игр по категории
#Написать автотест для проверки функциональности получения списка игр,
#отфильтрованных по определенной категории.
#тест не проходит, т.к. возвращает все игры 
import pytest
import requests
import random

BASE_URLS = [
    "https://release-gs.qa-playground.com/api/v1",
    "https://dev-gs.qa-playground.com/api/v1"
]

HEADERS = {
    "Authorization": "Bearer eyJhbGciOiJIUzI1NiIsImtpZCI6IldGZlRBQ0hzYUhvQ3VML1MiLCJ0eXAiOiJKV1QifQ.eyJpc3MiOiJodHRwczovL215a290cWJvY2t6dnphY2NjdWJ6LnN1cGFiYXNlLmNvL2F1dGgvdjEiLCJzdWIiOiIwMDhjN2NlNi01ZjM0LTRmNTktOWZlOC1hNzgzMjQzODY0NGEiLCJhdWQiOiJhdXRoZW50aWNhdGVkIiwiZXhwIjoxNzU3NTk5ODI5LCJpYXQiOjE3NTY5OTk4MjksImVtYWlsIjoibHRlN0B5YW5kZXgucnUiLCJwaG9uZSI6IiIsImFwcF9tZXRhZGF0YSI6eyJwcm92aWRlciI6ImVtYWlsIiwicHJvdmlkZXJzIjpbImVtYWlsIl19LCJ1c2VyX21ldGFkYXRhIjp7ImVtYWlsIjoibHRlN0B5YW5kZXgucnUiLCJlbWFpbF92ZXJpZmllZCI6dHJ1ZSwiZnVsbF9uYW1lIjoi0J_QsNCy0LXQuyIsInBob25lX3ZlcmlmaWVkIjpmYWxzZSwic3ViIjoiMDA4YzdjZTYtNWYzNC00ZjU5LTlmZTgtYTc4MzI0Mzg2NDRhIn0sInJvbGUiOiJhdXRoZW50aWNhdGVkIiwiYWFsIjoiYWFsMSIsImFtciI6W3sibWV0aG9kIjoiZW1haWwvc2lnbnVwIiwidGltZXN0YW1wIjoxNzU2OTk5ODI5fV0sInNlc3Npb25faWQiOiIyOWIwNjBkOC1kMWYzLTQ1NmUtOTU0Ny00ZjA2MDI2NThhOTEiLCJpc19hbm9ueW1vdXMiOmZhbHNlfQ.Gpsd_H72zjT6zGCc1yQyx1CP1y1ZbI7RfzFzfDlxBkI",
    "X-Task-Id": "API-10"
}

@pytest.mark.parametrize("base_url", BASE_URLS)
def test_get_games_by_category(base_url):
    # 1. Сброс тестовой среды
    r = requests.post(f"{base_url}/setup", headers=HEADERS)
    assert r.status_code in (200, 205), f"Setup error: {r.text}"
    print("\n--- Test environment setup completed ---")

    # 2. Получаем список всех игр
    r = requests.get(f"{base_url}/games", headers=HEADERS)
    assert r.status_code == 200
    games = r.json().get("games", [])
    assert games, "No games available"
    print(f"\nTotal games available: {len(games)}")

    # 3. Собираем все уникальные категории
    category_ids = set()
    for game in games:
        for cat_id in game.get("category_uuids", []):
            category_ids.add(cat_id)

    assert category_ids, "No categories found in games"
    print(f"Found categories: {category_ids}")

    # 4. Выбираем случайную категорию
    category_id = random.choice(list(category_ids))
    print(f"\nSelected category for filter: {category_id}")

    # 5. Получаем игры по категории
    r = requests.get(f"{base_url}/games?category={category_id}", headers=HEADERS)
    assert r.status_code == 200, f"Failed to get games by category: {r.text}"
    filtered_games = r.json().get("games", [])
    print(f"Total games returned for category {category_id}: {len(filtered_games)}")
    for game in filtered_games:
        print(f"- {game['title']} (UUID: {game['uuid']}, Categories: {game['category_uuids']}, Price: {game['price']})")

    # 6. Проверяем, что все игры имеют выбранную категорию
    for game in filtered_games:
        assert category_id in game.get("category_uuids", []), f"Game {game['title']} does not belong to category {category_id}"
