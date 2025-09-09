import pytest
import requests
import random

BASE_URLS = [
    "https://release-gs.qa-playground.com/api/v1",
    "https://dev-gs.qa-playground.com/api/v1"
]

HEADERS = {
    "Authorization": "Bearer eyJhbGciOiJIUzI1NiIsImtpZCI6IldGZlRBQ0hzYUhvQ3VML1MiLCJ0eXAiOiJKV1QifQ...",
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
