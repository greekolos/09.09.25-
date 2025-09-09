#API-9 - Получение информации об игре по ее ID
#Написать автотест для проверки функциональности получения информации о конкретной игре по ее ID.
#на 2 стенде нету игр, выдает не то(((
import pytest
import requests
import random

BASE_URLS = [
    "https://release-gs.qa-playground.com/api/v1",
    "https://dev-gs.qa-playground.com/api/v1"
]

HEADERS = {
    "Authorization": "Bearer eyJhbGciOiJIUzI1NiIsImtpZCI6IldGZlRBQ0hzYUhvQ3VML1MiLCJ0eXAiOiJKV1QifQ.eyJpc3MiOiJodHRwczovL215a290cWJvY2t6dnphY2NjdWJ6LnN1cGFiYXNlLmNvL2F1dGgvdjEiLCJzdWIiOiIwMDhjN2NlNi01ZjM0LTRmNTktOWZlOC1hNzgzMjQzODY0NGEiLCJhdWQiOiJhdXRoZW50aWNhdGVkIiwiZXhwIjoxNzU3NTk5ODI5LCJpYXQiOjE3NTY5OTk4MjksImVtYWlsIjoibHRlN0B5YW5kZXgucnUiLCJwaG9uZSI6IiIsImFwcF9tZXRhZGF0YSI6eyJwcm92aWRlciI6ImVtYWlsIiwicHJvdmlkZXJzIjpbImVtYWlsIl19LCJ1c2VyX21ldGFkYXRhIjp7ImVtYWlsIjoibHRlN0B5YW5kZXgucnUiLCJlbWFpbF92ZXJpZmllZCI6dHJ1ZSwiZnVsbF9uYW1lIjoi0J_QsNCy0LXQuyIsInBob25lX3ZlcmlmaWVkIjpmYWxzZSwic3ViIjoiMDA4YzdjZTYtNWYzNC00ZjU5LTlmZTgtYTc4MzI0Mzg2NDRhIn0sInJvbGUiOiJhdXRoZW50aWNhdGVkIiwiYWFsIjoiYWFsMSIsImFtciI6W3sibWV0aG9kIjoiZW1haWwvc2lnbnVwIiwidGltZXN0YW1wIjoxNzU2OTk5ODI5fV0sInNlc3Npb25faWQiOiIyOWIwNjBkOC1kMWYzLTQ1NmUtOTU0Ny00ZjA2MDI2NThhOTEiLCJpc19hbm9ueW1vdXMiOmZhbHNlfQ.Gpsd_H72zjT6zGCc1yQyx1CP1y1ZbI7RfzFzfDlxBkI",
    "X-Task-Id": "API-9"
}

@pytest.mark.parametrize("base_url", BASE_URLS)
def test_get_game_by_id(base_url):
    # 1. Сброс среды
    r = requests.post(f"{base_url}/setup", headers=HEADERS)
    assert r.status_code in (200, 205), f"Setup error: {r.text}"
    print("\n--- Test environment setup completed ---")

    # 2. Получаем список всех игр
    r = requests.get(f"{base_url}/games", headers=HEADERS)
    assert r.status_code == 200
    games = r.json().get("games", [])
    assert games, "No games available"
    print(f"\nTotal games available: {len(games)}")

    # 3. Выбираем игру с существующим UUID на этом стенде
    valid_games = []
    for game in games:
        # Проверяем, что GET /games/{uuid} не вернёт 404
        check = requests.get(f"{base_url}/games/{game['uuid']}", headers=HEADERS)
        if check.status_code == 200:
            valid_games.append(game)

    assert valid_games, "No valid games found on this environment"
    game = random.choice(valid_games)
    game_id = game["uuid"]
    print(f"\nSelected game for details:\nUUID: {game_id}\nTitle: {game['title']}\nPrice: {game['price']}")

    # 4. Получаем информацию о выбранной игре
    r = requests.get(f"{base_url}/games/{game_id}", headers=HEADERS)
    assert r.status_code == 200, f"Failed to get game info: {r.text}"

    game_data = r.json()
    print("\nGame details fetched:")
    for key, value in game_data.items():
        print(f"{key}: {value}")

    # 5. Проверяем корректность данных
    assert game_data["uuid"] == game_id, "Game UUID mismatch"
    assert game_data["title"] == game["title"], "Game title mismatch"
