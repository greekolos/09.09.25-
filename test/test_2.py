#API-2 - Поиск игр по ключевым словам или фразе
#Написать автотест для функциональности,
#которая позволяет пользователю искать игры по ключевым словам или фразе.
import pytest
import requests
import random

BASE_URLS = [
    "https://release-gs.qa-playground.com/api/v1",
    "https://dev-gs.qa-playground.com/api/v1"
]

HEADERS = {
    "Authorization": "Bearer eyJhbGciOiJIUzI1NiIsImtpZCI6IldGZlRBQ0hzYUhvQ3VML1MiLCJ0eXAiOiJKV1QifQ.eyJpc3MiOiJodHRwczovL215a290cWJvY2t6dnphY2NjdWJ6LnN1cGFiYXNlLmNvL2F1dGgvdjEiLCJzdWIiOiIwMDhjN2NlNi01ZjM0LTRmNTktOWZlOC1hNzgzMjQzODY0NGEiLCJhdWQiOiJhdXRoZW50aWNhdGVkIiwiZXhwIjoxNzU3NTk5ODI5LCJpYXQiOjE3NTY5OTk4MjksImVtYWlsIjoibHRlN0B5YW5kZXgucnUiLCJwaG9uZSI6IiIsImFwcF9tZXRhZGF0YSI6eyJwcm92aWRlciI6ImVtYWlsIiwicHJvdmlkZXJzIjpbImVtYWlsIl19LCJ1c2VyX21ldGFkYXRhIjp7ImVtYWlsIjoibHRlN0B5YW5kZXgucnUiLCJlbWFpbF92ZXJpZmllZCI6dHJ1ZSwiZnVsbF9uYW1lIjoi0J_QsNCy0LXQuyIsInBob25lX3ZlcmlmaWVkIjpmYWxzZSwic3ViIjoiMDA4YzdjZTYtNWYzNC00ZjU5LTlmZTgtYTc4MzI0Mzg2NDRhIn0sInJvbGUiOiJhdXRoZW50aWNhdGVkIiwiYWFsIjoiYWFsMSIsImFtciI6W3sibWV0aG9kIjoiZW1haWwvc2lnbnVwIiwidGltZXN0YW1wIjoxNzU2OTk5ODI5fV0sInNlc3Npb25faWQiOiIyOWIwNjBkOC1kMWYzLTQ1NmUtOTU0Ny00ZjA2MDI2NThhOTEiLCJpc19hbm9ueW1vdXMiOmZhbHNlfQ.Gpsd_H72zjT6zGCc1yQyx1CP1y1ZbI7RfzFzfDlxBkI",
    "X-Task-Id": "API-2"
}

@pytest.mark.parametrize("base_url", BASE_URLS)
def test_search_games_by_keyword(base_url):
    # 1. Сброс тестовой среды
    r = requests.post(f"{base_url}/setup", headers=HEADERS)
    assert r.status_code in (200, 205), f"Setup error: {r.text}"

    # 2. Получаем список всех игр
    r = requests.get(f"{base_url}/games", headers=HEADERS)
    assert r.status_code == 200, f"Failed to fetch games: {r.text}"
    games_data = r.json()
    games_list = games_data.get("games", [])
    assert games_list, "Список игр пуст"

    # 3. Выбираем случайную игру и слово из её названия
    random_game = random.choice(games_list)
    title_words = random_game["title"].split()
    search_query = random.choice(title_words)  # одно слово из названия

    print(f"\nBase URL: {base_url}")
    print(f"Selected game: {random_game['title']}")
    print(f"Search query: '{search_query}'")

    # 4. Поиск игры по ключевому слову
    r = requests.get(f"{base_url}/games/search", headers=HEADERS, params={"query": search_query})
    assert r.status_code == 200, f"Search request failed: {r.text}"

    search_results = r.json().get("games", [])
    print(f"Number of search results: {len(search_results)}")
    assert search_results, "Поиск не вернул ни одной игры"

    # 5. Проверяем, что хотя бы одна игра содержит ключевое слово
    if not any(search_query.lower() in game["title"].lower() for game in search_results):
        raise AssertionError(
            f"None of the search results contain the query '{search_query}'. "
            f"Search results: {[game['title'] for game in search_results]}"
        )
