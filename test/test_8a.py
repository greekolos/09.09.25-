import pytest
import requests
import random

BASE_URLS = [
    "https://release-gs.qa-playground.com/api/v1",
    "https://dev-gs.qa-playground.com/api/v1"
]

HEADERS = {
    "Authorization": "Bearer eyJhbGciOiJIUzI1NiIsImtpZCI6IldGZlRBQ0hzYUhvQ3VML1MiLCJ0eXAiOiJKV1QifQ.eyJpc3MiOiJodHRwczovL215a290cWJvY2t6dnphY2NjdWJ6LnN1cGFiYXNlLmNvL2F1dGgvdjEiLCJzdWIiOiIwMDhjN2NlNi01ZjM0LTRmNTktOWZlOC1hNzgzMjQzODY0NGEiLCJhdWQiOiJhdXRoZW50aWNhdGVkIiwiZXhwIjoxNzU3NTk5ODI5LCJpYXQiOjE3NTY5OTk4MjksImVtYWlsIjoibHRlN0B5YW5kZXgucnUiLCJwaG9uZSI6IiIsImFwcF9tZXRhZGF0YSI6eyJwcm92aWRlciI6ImVtYWlsIiwicHJvdmlkZXJzIjpbImVtYWlsIl19LCJ1c2VyX21ldGFkYXRhIjp7ImVtYWlsIjoibHRlN0B5YW5kZXgucnUiLCJlbWFpbF92ZXJpZmllZCI6dHJ1ZSwiZnVsbF9uYW1lIjoi0J_QsNCy0LXQuyIsInBob25lX3ZlcmlmaWVkIjpmYWxzZSwic3ViIjoiMDA4YzdjZTYtNWYzNC00ZjU5LTlmZTgtYTc4MzI0Mzg2NDRhIn0sInJvbGUiOiJhdXRoZW50aWNhdGVkIiwiYWFsIjoiYWFsMSIsImFtciI6W3sibWV0aG9kIjoiZW1haWwvc2lnbnVwIiwidGltZXN0YW1wIjoxNzU2OTk5ODI5fV0sInNlc3Npb25faWQiOiIyOWIwNjBkOC1kMWYzLTQ1NmUtOTU0Ny00ZjA2MDI2NThhOTEiLCJpc19hbm9ueW1vdXMiOmZhbHNlfQ.Gpsd_H72zjT6zGCc1yQyx1CP1y1ZbI7RfzFzfDlxBkI",
    "X-Task-Id": "API-8"
}

@pytest.mark.parametrize("base_url", BASE_URLS)
def test_remove_game_from_wishlist(base_url):
    # 1. Сброс тестовой среды
    r = requests.post(f"{base_url}/setup", headers=HEADERS)
    assert r.status_code in (200, 205), f"Setup error: {r.text}"
    print("\n--- Test environment setup completed ---")

    # 2. Получаем список пользователей
    r = requests.get(f"{base_url}/users", headers=HEADERS)
    assert r.status_code == 200
    users = r.json().get("users", [])
    assert users, "No users found"

    # 3. Выбираем пользователя
    user = random.choice(users)
    user_uuid = user["uuid"]
    print(f"\nSelected user:\nUUID: {user_uuid}\nName: {user['name']}\nEmail: {user['email']}")

    # 4. Получаем список игр пользователя (wishlist)
    r = requests.get(f"{base_url}/users/{user_uuid}/wishlist/", headers=HEADERS)
    assert r.status_code == 200
    wishlist = r.json().get("games", [])
    print(f"\nUser wishlist before deletion ({len(wishlist)} games):")
    for game in wishlist:
        print(f"- {game['title']} (UUID: {game['uuid']}, Price: {game['price']})")

    # 5. Если wishlist пустой — добавляем случайную игру
    if not wishlist:
        r = requests.get(f"{base_url}/games", headers=HEADERS)
        assert r.status_code == 200
        all_games = r.json().get("games", [])
        assert all_games, "No games available to add"
        game_to_add = random.choice(all_games)
        r = requests.post(f"{base_url}/users/{user_uuid}/wishlist/add", headers=HEADERS, json={"item_uuid": game_to_add["uuid"]})
        assert r.status_code == 200, f"Failed to add game to wishlist: {r.text}"
        print(f"\nWishlist was empty, added game: {game_to_add['title']} (UUID: {game_to_add['uuid']})")
        wishlist = [game_to_add]

    # 6. Выбираем игру для удаления
    game_to_delete = random.choice(wishlist)
    game_uuid = game_to_delete["uuid"]
    print(f"\nGame selected for deletion:\nTitle: {game_to_delete['title']}\nUUID: {game_uuid}")

    # 7. Удаляем игру
    r = requests.post(f"{base_url}/users/{user_uuid}/wishlist/remove", headers=HEADERS, json={"item_uuid": game_uuid})
    assert r.status_code == 200, f"Failed to remove game: {r.text}"
    print("\nGame deletion request sent successfully.")

    # 8. Проверяем результат
    r = requests.get(f"{base_url}/users/{user_uuid}/wishlist/", headers=HEADERS)
    assert r.status_code == 200
    updated_wishlist = r.json().get("games", [])
    print(f"\nUser wishlist after deletion ({len(updated_wishlist)} games):")
    for game in updated_wishlist:
        print(f"- {game['title']} (UUID: {game['uuid']}, Price: {game['price']})")

    assert all(g["uuid"] != game_uuid for g in updated_wishlist), "Game still exists in wishlist after deletion"
    print("\n✅ Game successfully removed from wishlist.")
