#API-8 - Удаление товара из списка желаний
#Написать автотест для проверки функциональности удаления игры из списка желаний пользователя.
#если нету игры, добавляет а затем удаляет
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

def print_wishlist_table(wishlist, title="Wishlist"):
    print(f"\n{title} ({len(wishlist)} games):")
    print(f"{'UUID':36} | {'Title':30} | {'Price':>6}")
    print("-"*78)
    for game in wishlist:
        print(f"{game['uuid']:36} | {game['title'][:30]:30} | {game['price']:6}")

@pytest.mark.parametrize("base_url", BASE_URLS)
def test_remove_game_from_wishlist(base_url):
    # 1. Сброс среды
    r = requests.post(f"{base_url}/setup", headers=HEADERS)
    assert r.status_code in (200, 205), f"Setup error: {r.text}"
    print("\n--- Test environment setup completed ---")

    # 2. Получаем пользователей
    r = requests.get(f"{base_url}/users", headers=HEADERS)
    assert r.status_code == 200
    users = r.json().get("users", [])
    assert users, "No users found"

    # 3. Выбираем пользователя
    user = random.choice(users)
    user_uuid = user["uuid"]
    print(f"\nSelected user:\nUUID: {user_uuid}\nName: {user['name']}\nEmail: {user['email']}")

    # 4. Получаем wishlist
    r = requests.get(f"{base_url}/users/{user_uuid}/wishlist/", headers=HEADERS)
    assert r.status_code == 200
    wishlist = r.json().get("games", [])
    print_wishlist_table(wishlist, "User wishlist before deletion")

    # 5. Если wishlist пуст — добавляем случайную игру
    if not wishlist:
        r = requests.get(f"{base_url}/games", headers=HEADERS)
        assert r.status_code == 200
        all_games = r.json().get("games", [])
        assert all_games, "No games available to add"
        game_to_add = random.choice(all_games)
        r = requests.post(f"{base_url}/users/{user_uuid}/wishlist/add", headers=HEADERS, json={"item_uuid": game_to_add["uuid"]})
        assert r.status_code == 200, f"Failed to add game: {r.text}"
        wishlist = [game_to_add]
        print_wishlist_table(wishlist, "Wishlist after adding a game")

    # 6. Выбираем игру для удаления
    game_to_delete = random.choice(wishlist)
    print(f"\nGame selected for deletion:\nUUID: {game_to_delete['uuid']}\nTitle: {game_to_delete['title']}\nPrice: {game_to_delete['price']}")

    # 7. Удаляем игру
    r = requests.post(f"{base_url}/users/{user_uuid}/wishlist/remove", headers=HEADERS, json={"item_uuid": game_to_delete["uuid"]})
    assert r.status_code == 200, f"Failed to remove game: {r.text}"
    print("\nGame deletion request sent successfully.")

    # 8. Проверяем результат
    r = requests.get(f"{base_url}/users/{user_uuid}/wishlist/", headers=HEADERS)
    assert r.status_code == 200
    updated_wishlist = r.json().get("games", [])
    print_wishlist_table(updated_wishlist, "User wishlist after deletion")

    assert all(g["uuid"] != game_to_delete["uuid"] for g in updated_wishlist), "Game still exists in wishlist after deletion"
    print("\n✅ Game successfully removed from wishlist.")
