import requests

def search_anime(title: str):
    url = f"https://api.jikan.moe/v4/anime?q={title}&limit=5"
    response = requests.get(url)

    if response.status_code != 200:
        return {"error": "Failed to fetch data"}

    data = response.json()
    results = data.get("data", [])

    animes = []
    for anime in results:
        animes.append({
            "title": anime.get("title"),
            "score": anime.get("score"),
            "episodes": anime.get("episodes"),
            "url": anime.get("url")
        })

    return {"query": title, "results": animes}